"""Unit tests for tools/dossier_check.py."""

from __future__ import annotations

import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import dossier_check as dc  # noqa: E402

DATE = "2026-12-15"


def base_dossier() -> dict:
    sources = []
    for i in range(1, 11):
        sources.append(
            {
                "id": f"S{i}",
                "type": "journal-article",
                "title": f"Verified test source {i}",
                "authors": ["A. Author"],
                "year": 2020 + (i % 5),
                "venue": "Test Venue",
                "doi": f"10.1000/test.{i}",
                "url": f"https://doi.org/10.1000/test.{i}",
                "peer_review": "peer-reviewed",
                "verified_at": DATE,
            }
        )
    return {
        "schema_version": "1.0",
        "repo": "https://github.com/yimeng2026/example",
        "repo_name": "example",
        "generated_at": DATE,
        "research_question": "Does the component improve a pre-registered baseline under fixed seeds?",
        "verdict": "tool_archive",
        "verdict_rationale": "The current evidence supports a reference implementation, not a novel paper claim.",
        "claims": [
            {
                "id": "C1",
                "statement": "The pipeline reproduces byte-identical output for a fixed input and seed.",
                "evidence": ["S1", "S2"],
                "boundary": ["Does not establish musical quality or physical validity."],
            }
        ],
        "prior_art": {"literature": ["S1", "S2"], "patents": ["P1"]},
        "novelty": {
            "summary": "The combination of deterministic export and replay capsules is not covered by the closest work.",
            "novelty_level": "low",
            "closest_prior_art": ["S1"],
            "differentiators": ["Deterministic byte-level replay across machines."],
        },
        "evidence_plan": {
            "preregistered_criteria": ["Fixed seed, fixed snapshot hash, MAE improvement >= 10%."],
            "controls": ["Ablation without the deterministic export path."],
            "null_models": ["Training-set mean predictor."],
            "failure_conditions": ["Replay hash mismatch on a second machine."],
        },
        "patent_landscape": {
            "search_queries": [
                {
                    "id": "Q1",
                    "database": "Google Patents",
                    "query": '("music notation" OR MIDI) AND conversion',
                    "executed_at": DATE,
                    "notes": "9 results",
                }
            ],
            "patents": [
                {
                    "id": "P1",
                    "publication_number": "US1234567A1",
                    "title": "Music notation conversion system",
                    "assignee": "Example Corp",
                    "publication_date": "2020-01-01",
                    "status": "授权",
                    "status_source": "Espacenet Legal status",
                    "source_url": "https://patents.google.com/patent/US1234567A1/en",
                    "query_ref": "Q1",
                }
            ],
            "summary": "Dense landscape around notation conversion; no exact match for deterministic replay.",
        },
        "license_fTO": {
            "license": "MIT",
            "fto_risk": "medium",
            "notes": ["Upstream data is CC BY 4.0."],
            "disclaimer": "本文件不构成法律意见；FTO 需专业机构复核。",
        },
        "publication_path": {
            "targets": ["ISMIR tool paper"],
            "preprint": "arXiv",
            "artifacts": ["tag v0.1", "replay capsule"],
        },
        "limitations": [
            "Only one dataset and one seed were tested.",
            "Patent legal status was not re-checked in CNIPA.",
            "No human evaluation of output quality.",
        ],
        "sources": sources,
    }


class DossierCheckTests(unittest.TestCase):
    def write(self, data: dict, suffix: str = ".yaml") -> Path:
        tmp = tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8")
        if suffix == ".json":
            json.dump(data, tmp)
        else:
            import yaml

            yaml.safe_dump(data, tmp, allow_unicode=True, sort_keys=False)
        tmp.close()
        self.addCleanup(Path(tmp.name).unlink)
        return Path(tmp.name)

    def run_checker(self, path: Path, *extra: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = dc.main([str(path), *extra])
        return code, out.getvalue(), err.getvalue()

    def test_valid_dossier_passes(self) -> None:
        code, out, _ = self.run_checker(self.write(base_dossier()))
        self.assertEqual(code, 0, out)
        self.assertIn("RESULT: PASS", out)
        self.assertIn("sources=10", out)

    def test_json_input_is_supported(self) -> None:
        code, out, _ = self.run_checker(self.write(base_dossier(), ".json"))
        self.assertEqual(code, 0, out)

    def test_missing_required_field_fails(self) -> None:
        data = base_dossier()
        del data["research_question"]
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("missing fields", out)

    def test_too_few_sources_fails(self) -> None:
        data = base_dossier()
        data["sources"] = data["sources"][:9]
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("9 sources found, 10 required", out)

    def test_min_sources_override(self) -> None:
        data = base_dossier()
        data["sources"] = data["sources"][:2]
        data["claims"][0]["evidence"] = ["S1"]
        data["prior_art"]["literature"] = ["S1"]
        data["novelty"]["closest_prior_art"] = ["S1"]
        code, out, _ = self.run_checker(self.write(data), "--min-sources", "2")
        self.assertEqual(code, 0, out)

    def test_dangling_evidence_fails(self) -> None:
        data = base_dossier()
        data["claims"][0]["evidence"] = ["S99"]
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("unknown source ids", out)

    def test_claim_without_boundary_fails(self) -> None:
        data = base_dossier()
        data["claims"][0]["boundary"] = []
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("no boundary", out)

    def test_bad_doi_fails(self) -> None:
        data = base_dossier()
        data["sources"][0]["doi"] = "doi:not-a-doi"
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("invalid DOI", out)

    def test_source_without_identifier_fails(self) -> None:
        data = base_dossier()
        del data["sources"][0]["doi"]
        del data["sources"][0]["url"]
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("needs a DOI or URL", out)

    def test_patent_missing_status_fails(self) -> None:
        data = base_dossier()
        del data["patent_landscape"]["patents"][0]["status"]
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("legal status missing", out)

    def test_patent_missing_search_query_fails(self) -> None:
        data = base_dossier()
        data["patent_landscape"]["search_queries"] = []
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("no search query", out)

    def test_unconfirmed_patent_status_is_not_verified(self) -> None:
        data = base_dossier()
        data["patent_landscape"]["patents"][0]["status"] = "未确认（未在 Espacenet 复核）"
        path = self.write(data)
        code, out, _ = self.run_checker(path)
        self.assertEqual(code, 0, out)
        self.assertIn("[NOT_VERIFIED]", out)
        code_strict, _, _ = self.run_checker(path, "--strict")
        self.assertEqual(code_strict, 1)

    def test_missing_legal_disclaimer_fails(self) -> None:
        data = base_dossier()
        data["license_fTO"]["disclaimer"] = "Please read the license."
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("not legal advice", out)

    def test_novelty_none_with_paper_verdict_fails(self) -> None:
        data = base_dossier()
        data["novelty"]["novelty_level"] = "none"
        data["verdict"] = "paper"
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("novelty.verdict_consistency", out)

    def test_patent_query_ref_must_resolve(self) -> None:
        data = base_dossier()
        data["patent_landscape"]["patents"][0]["query_ref"] = "Q9"
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("does not match a search query", out)

    def test_json_output_is_machine_readable(self) -> None:
        code, out, _ = self.run_checker(self.write(base_dossier()), "--json")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(payload[0]["result"], "PASS")
        self.assertEqual(payload[0]["counts"]["fail"], 0)

    def test_template_fails_until_filled(self) -> None:
        template = ROOT / "templates" / "dossier.yaml"
        code, out, _ = self.run_checker(template)
        self.assertEqual(code, 1)
        self.assertIn("RESULT: FAIL", out)

    def test_bad_repo_url_fails(self) -> None:
        data = copy.deepcopy(base_dossier())
        data["repo"] = "yimeng2026/example"
        code, out, _ = self.run_checker(self.write(data))
        self.assertEqual(code, 1)
        self.assertIn("repo must be a GitHub URL", out)


if __name__ == "__main__":
    unittest.main()
