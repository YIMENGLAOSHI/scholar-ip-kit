#!/usr/bin/env python3
"""Validate an academic/patent pre-dossier.

Checks required fields, citation formats (DOI/URL/patent publication number),
whether every claim has evidence and a boundary, and whether the patent section
records both search queries and legal-status provenance. Missing or unverifiable
items are reported as FAIL or NOT_VERIFIED; nothing is silently repaired.

Usage:
    python3 tools/dossier_check.py dossiers/TOE-SYLVA/dossier.yaml
    python3 tools/dossier_check.py dossiers/*/dossier.yaml --min-sources 10
    python3 tools/dossier_check.py --json dossiers/*/dossier.yaml

Exit codes: 0 = no FAIL; 1 = at least one FAIL (or NOT_VERIFIED with --strict);
2 = file cannot be read or parsed.

The checker is offline and deterministic. It validates recorded metadata, not the
truth of the underlying paper or the legal status of a patent.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any, Iterable

PASS = "PASS"
FAIL = "FAIL"
NOT_VERIFIED = "NOT_VERIFIED"

DOI_RE = re.compile(r"^10\.[0-9]{4,9}/\S+$")
URL_RE = re.compile(r"^https?://\S+$")
REPO_RE = re.compile(r"^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PATENT_RE = re.compile(
    r"^(US[0-9]{7,11}[A-Z][0-9]?"
    r"|US[0-9]{4}/[0-9]{6,7}[A-Z][0-9]?"
    r"|EP[0-9]{7}[A-Z][0-9]?"
    r"|WO[0-9]{4}/[0-9]{6}"
    r"|CN[0-9]{8,12}[A-Z][0-9]?"
    r"|JP[0-9]{4}-?[0-9]{6}[A-Z]?"
    r"|KR[0-9]{10}[A-Z][0-9]?)$"
)
SOURCE_TYPES = {
    "journal-article",
    "conference-paper",
    "preprint",
    "book",
    "standard",
    "dataset",
    "web",
    "corporate-disclosure",
}
PEER_REVIEW = {"peer-reviewed", "preprint", "corporate-disclosure", "unverified"}
VERDICTS = {"paper", "patent_candidate", "tool_archive"}
NOVELTY_LEVELS = {"high", "moderate", "low", "none"}
FTO_RISKS = {"low", "medium", "high", "unknown"}
UNCONFIRMED_MARKERS = ("未确认", "未核实", "unconfirmed", "unknown", "not verified", "未复核")
REQUIRED = [
    "schema_version",
    "repo",
    "repo_name",
    "generated_at",
    "research_question",
    "verdict",
    "verdict_rationale",
    "claims",
    "prior_art",
    "novelty",
    "evidence_plan",
    "patent_landscape",
    "license_fTO",
    "publication_path",
    "limitations",
    "sources",
]


class DossierError(Exception):
    """Input file cannot be loaded as a dossier."""


def load_dossier(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    suffix = path.suffix.lower()
    if suffix == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise DossierError(f"{path}: invalid JSON: {exc}") from exc
    elif suffix in {".yaml", ".yml"}:
        try:
            import yaml  # type: ignore
        except ImportError as exc:
            raise DossierError(
                f"{path}: reading YAML needs PyYAML. Install with "
                "'python3 -m pip install pyyaml' or convert the dossier to JSON."
            ) from exc
        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as exc:  # type: ignore[attr-defined]
            raise DossierError(f"{path}: invalid YAML: {exc}") from exc
    else:
        raise DossierError(f"{path}: expected .json, .yaml or .yml")
    if not isinstance(data, dict):
        raise DossierError(f"{path}: top level must be a mapping/object")
    return data


def is_text(value: Any, minimum: int = 1) -> bool:
    return isinstance(value, str) and len(value.strip()) >= minimum


def is_date(value: Any) -> bool:
    if not isinstance(value, str) or not DATE_RE.match(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def iter_text(items: Iterable[Any]) -> Iterable[str]:
    for item in items:
        if isinstance(item, str):
            yield item


class Report:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.checks: list[dict[str, str]] = []

    def add(self, status: str, check_id: str, message: str) -> None:
        self.checks.append({"status": status, "id": check_id, "message": message})

    def summary(self) -> dict[str, int]:
        return {
            "pass": sum(c["status"] == PASS for c in self.checks),
            "fail": sum(c["status"] == FAIL for c in self.checks),
            "not_verified": sum(c["status"] == NOT_VERIFIED for c in self.checks),
        }


def check_sources(report: Report, sources: list[Any], min_sources: int) -> tuple[set[str], dict[str, dict[str, Any]]]:
    ids: set[str] = set()
    by_id: dict[str, dict[str, Any]] = {}
    if len(sources) < min_sources:
        report.add(
            FAIL,
            "sources.count",
            f"{len(sources)} sources found, {min_sources} required",
        )
    else:
        report.add(PASS, "sources.count", f"{len(sources)} sources (minimum {min_sources})")

    for index, raw in enumerate(sources):
        label = f"sources[{index}]"
        if not isinstance(raw, dict):
            report.add(FAIL, label, "source entry must be a mapping")
            continue
        sid = raw.get("id")
        if not is_text(sid):
            report.add(FAIL, f"{label}.id", "missing source id")
            continue
        if sid in ids:
            report.add(FAIL, f"{label}.id", f"duplicate source id {sid}")
        ids.add(sid)
        by_id[sid] = raw
        label = f"sources[{sid}]"

        source_type = raw.get("type")
        if source_type not in SOURCE_TYPES:
            report.add(FAIL, f"{label}.type", f"invalid type {source_type!r}")
        if not is_text(raw.get("title"), 3):
            report.add(FAIL, f"{label}.title", "missing title")
        authors = raw.get("authors")
        if not isinstance(authors, list) or not authors or not all(is_text(a) for a in authors):
            report.add(FAIL, f"{label}.authors", "authors must be a non-empty list")
        year = raw.get("year")
        if not isinstance(year, int) or not 1900 <= year <= 2100:
            report.add(FAIL, f"{label}.year", f"invalid year {year!r}")
        if not isinstance(raw.get("venue"), str):
            report.add(FAIL, f"{label}.venue", "venue must be a string (may be empty)")
        peer = raw.get("peer_review")
        if peer not in PEER_REVIEW:
            report.add(FAIL, f"{label}.peer_review", f"invalid peer_review {peer!r}")
        elif peer == "unverified":
            report.add(NOT_VERIFIED, f"{label}.peer_review", "source status recorded as unverified")
        if not is_date(raw.get("verified_at")):
            report.add(FAIL, f"{label}.verified_at", "verified_at must be YYYY-MM-DD")

        doi = raw.get("doi")
        url = raw.get("url")
        if doi is None and url is None:
            report.add(FAIL, f"{label}.identifier", "needs a DOI or URL")
        if doi is not None and (not isinstance(doi, str) or not DOI_RE.match(doi)):
            report.add(FAIL, f"{label}.doi", f"invalid DOI format {doi!r}")
        if url is not None and (not isinstance(url, str) or not URL_RE.match(url)):
            report.add(FAIL, f"{label}.url", f"invalid URL {url!r}")
        if doi and not url:
            report.add(NOT_VERIFIED, f"{label}.url", "only a DOI is recorded; resolver not checked offline")

    return ids, by_id


def check_claims(report: Report, claims: list[Any], source_ids: set[str]) -> int:
    if not claims:
        report.add(FAIL, "claims", "at least one claim is required")
        return 0
    seen: set[str] = set()
    for index, raw in enumerate(claims):
        label = f"claims[{index}]"
        if not isinstance(raw, dict):
            report.add(FAIL, label, "claim must be a mapping")
            continue
        cid = raw.get("id")
        if not is_text(cid) or not re.match(r"^C[0-9]+$", str(cid)):
            report.add(FAIL, f"{label}.id", f"invalid claim id {cid!r}")
        elif cid in seen:
            report.add(FAIL, f"{label}.id", f"duplicate claim id {cid}")
        else:
            seen.add(str(cid))
        if not is_text(raw.get("statement"), 20):
            report.add(FAIL, f"{label}.statement", "statement missing or shorter than 20 characters")
        evidence = as_list(raw.get("evidence"))
        if not evidence:
            report.add(FAIL, f"{label}.evidence", "claim has no evidence")
        else:
            unresolved = [e for e in evidence if e not in source_ids]
            if unresolved:
                report.add(FAIL, f"{label}.evidence", f"unknown source ids: {unresolved}")
            else:
                report.add(PASS, f"{label}.evidence", f"{len(evidence)} evidence sources resolve")
        boundary = [b for b in iter_text(as_list(raw.get("boundary"))) if b.strip()]
        if not boundary:
            report.add(FAIL, f"{label}.boundary", "claim has no boundary / non-claim")
        elif len(boundary) < 1:
            report.add(FAIL, f"{label}.boundary", "boundary must contain at least one item")
    return len(claims)


def check_prior_art(report: Report, prior_art: Any, source_ids: set[str], patent_ids: set[str]) -> None:
    if not isinstance(prior_art, dict):
        report.add(FAIL, "prior_art", "prior_art must be a mapping")
        return
    lit = as_list(prior_art.get("literature"))
    if not lit:
        report.add(FAIL, "prior_art.literature", "no literature references")
    else:
        missing = [x for x in lit if x not in source_ids]
        if missing:
            report.add(FAIL, "prior_art.literature", f"unknown source ids: {missing}")
        else:
            report.add(PASS, "prior_art.literature", f"{len(lit)} literature references resolve")
    patents = as_list(prior_art.get("patents"))
    if not patents:
        report.add(NOT_VERIFIED, "prior_art.patents", "no patent prior art referenced")
    else:
        missing = [x for x in patents if x not in patent_ids]
        if missing:
            report.add(FAIL, "prior_art.patents", f"unknown patent ids: {missing}")
        else:
            report.add(PASS, "prior_art.patents", f"{len(patents)} patent references resolve")


def check_novelty(report: Report, novelty: Any, source_ids: set[str], verdict: Any) -> None:
    if not isinstance(novelty, dict):
        report.add(FAIL, "novelty", "novelty must be a mapping")
        return
    if not is_text(novelty.get("summary"), 20):
        report.add(FAIL, "novelty.summary", "novelty summary missing or too short")
    level = novelty.get("novelty_level")
    if level not in NOVELTY_LEVELS:
        report.add(FAIL, "novelty.novelty_level", f"invalid novelty level {level!r}")
    elif level == "none" and verdict in VERDICTS - {"tool_archive"}:
        report.add(
            FAIL,
            "novelty.verdict_consistency",
            "novelty_level is 'none' but verdict claims paper/patent value",
        )
    closest = as_list(novelty.get("closest_prior_art"))
    if not closest:
        report.add(FAIL, "novelty.closest_prior_art", "no closest prior art recorded")
    else:
        missing = [x for x in closest if x not in source_ids]
        if missing:
            report.add(FAIL, "novelty.closest_prior_art", f"unknown source ids: {missing}")
    diffs = [d for d in iter_text(as_list(novelty.get("differentiators"))) if d.strip()]
    if not diffs:
        report.add(FAIL, "novelty.differentiators", "no differentiators recorded")
    else:
        report.add(PASS, "novelty.differentiators", f"{len(diffs)} differentiators")


def check_evidence_plan(report: Report, plan: Any) -> None:
    if not isinstance(plan, dict):
        report.add(FAIL, "evidence_plan", "evidence_plan must be a mapping")
        return
    for key in ("preregistered_criteria", "controls", "null_models", "failure_conditions"):
        values = [v for v in iter_text(as_list(plan.get(key))) if v.strip()]
        if not values:
            report.add(FAIL, f"evidence_plan.{key}", "missing or empty")
        else:
            report.add(PASS, f"evidence_plan.{key}", f"{len(values)} item(s)")


def check_patents(report: Report, landscape: Any) -> int:
    if not isinstance(landscape, dict):
        report.add(FAIL, "patent_landscape", "patent_landscape must be a mapping")
        return 0
    if not is_text(landscape.get("summary"), 10):
        report.add(FAIL, "patent_landscape.summary", "missing summary")

    queries = as_list(landscape.get("search_queries"))
    query_ids: set[str] = set()
    if not queries:
        report.add(FAIL, "patent_landscape.search_queries", "no search query recorded")
    for index, raw in enumerate(queries):
        label = f"patent_landscape.search_queries[{index}]"
        if not isinstance(raw, dict):
            report.add(FAIL, label, "query must be a mapping")
            continue
        qid = raw.get("id")
        if not is_text(qid) or not re.match(r"^Q[0-9]+$", str(qid)):
            report.add(FAIL, f"{label}.id", f"invalid query id {qid!r}")
        elif qid in query_ids:
            report.add(FAIL, f"{label}.id", f"duplicate query id {qid}")
        else:
            query_ids.add(str(qid))
        if not is_text(raw.get("database"), 2):
            report.add(FAIL, f"{label}.database", "database missing")
        if not is_text(raw.get("query"), 2):
            report.add(FAIL, f"{label}.query", "search string missing")
        if not is_date(raw.get("executed_at")):
            report.add(FAIL, f"{label}.executed_at", "executed_at must be YYYY-MM-DD")

    patents = as_list(landscape.get("patents"))
    if not patents:
        report.add(NOT_VERIFIED, "patent_landscape.patents", "no patent publication found or recorded")
    patent_ids: set[str] = set()
    for index, raw in enumerate(patents):
        label = f"patent_landscape.patents[{index}]"
        if not isinstance(raw, dict):
            report.add(FAIL, label, "patent must be a mapping")
            continue
        pid = raw.get("id")
        if not is_text(pid) or not re.match(r"^P[0-9]+$", str(pid)):
            report.add(FAIL, f"{label}.id", f"invalid patent id {pid!r}")
        elif pid in patent_ids:
            report.add(FAIL, f"{label}.id", f"duplicate patent id {pid}")
        else:
            patent_ids.add(str(pid))
        number = raw.get("publication_number")
        if not isinstance(number, str) or not PATENT_RE.match(number):
            report.add(FAIL, f"{label}.publication_number", f"invalid publication number {number!r}")
        if not is_text(raw.get("title"), 3):
            report.add(FAIL, f"{label}.title", "title missing")
        if not is_text(raw.get("assignee"), 2):
            report.add(FAIL, f"{label}.assignee", "assignee missing")
        if not is_text(raw.get("publication_date"), 4):
            report.add(FAIL, f"{label}.publication_date", "publication date missing")
        if not is_text(raw.get("status"), 2):
            report.add(FAIL, f"{label}.status", "legal status missing")
        elif any(marker in raw["status"].lower() for marker in UNCONFIRMED_MARKERS):
            report.add(
                NOT_VERIFIED,
                f"{label}.status",
                "status recorded but not confirmed in a legal-status register",
            )
        if not is_text(raw.get("status_source"), 2):
            report.add(FAIL, f"{label}.status_source", "status provenance missing")
        url = raw.get("source_url")
        if not isinstance(url, str) or not URL_RE.match(url):
            report.add(FAIL, f"{label}.source_url", "source URL missing or invalid")
        ref = raw.get("query_ref")
        if ref not in query_ids:
            report.add(FAIL, f"{label}.query_ref", f"query_ref {ref!r} does not match a search query")
    return len(patents)


def check_license(report: Report, license_block: Any) -> None:
    if not isinstance(license_block, dict):
        report.add(FAIL, "license_fTO", "license_fTO must be a mapping")
        return
    if not is_text(license_block.get("license"), 2):
        report.add(FAIL, "license_fTO.license", "license missing")
    risk = license_block.get("fto_risk")
    if risk not in FTO_RISKS:
        report.add(FAIL, "license_fTO.fto_risk", f"invalid fto_risk {risk!r}")
    elif risk == "unknown":
        report.add(NOT_VERIFIED, "license_fTO.fto_risk", "FTO risk recorded as unknown")
    notes = [n for n in iter_text(as_list(license_block.get("notes"))) if n.strip()]
    if not notes:
        report.add(FAIL, "license_fTO.notes", "no license/FTO notes")
    disclaimer = license_block.get("disclaimer")
    if not is_text(disclaimer, 10):
        report.add(FAIL, "license_fTO.disclaimer", "disclaimer missing")
    elif not any(
        x in str(disclaimer).lower()
        for x in ("非法律意见", "不构成法律意见", "not legal advice")
    ):
        report.add(
            FAIL,
            "license_fTO.disclaimer",
            "disclaimer must state that this is not legal advice",
        )


def check_publication(report: Report, publication: Any) -> None:
    if not isinstance(publication, dict):
        report.add(FAIL, "publication_path", "publication_path must be a mapping")
        return
    targets = [t for t in iter_text(as_list(publication.get("targets"))) if t.strip()]
    if not targets:
        report.add(FAIL, "publication_path.targets", "no publication target")
    else:
        report.add(PASS, "publication_path.targets", f"{len(targets)} target(s)")


def validate(data: dict[str, Any], path: Path, min_sources: int) -> Report:
    report = Report(path)
    missing = [key for key in REQUIRED if key not in data]
    if missing:
        report.add(FAIL, "top.required", f"missing fields: {missing}")
    else:
        report.add(PASS, "top.required", "all required fields present")

    if data.get("schema_version") != "1.0":
        report.add(FAIL, "schema_version", "must be '1.0'")
    repo = data.get("repo")
    if not isinstance(repo, str) or not REPO_RE.match(repo):
        report.add(FAIL, "repo", f"repo must be a GitHub URL, got {repo!r}")
    if not is_text(data.get("repo_name")):
        report.add(FAIL, "repo_name", "repo_name missing")
    if not is_date(data.get("generated_at")):
        report.add(FAIL, "generated_at", "generated_at must be YYYY-MM-DD")
    if not is_text(data.get("research_question"), 20):
        report.add(FAIL, "research_question", "research_question missing or shorter than 20 characters")
    verdict = data.get("verdict")
    if verdict not in VERDICTS:
        report.add(FAIL, "verdict", f"invalid verdict {verdict!r}")
    if not is_text(data.get("verdict_rationale"), 20):
        report.add(FAIL, "verdict_rationale", "verdict_rationale missing or too short")

    sources = as_list(data.get("sources"))
    source_ids, _ = check_sources(report, sources, min_sources)
    claim_count = check_claims(report, as_list(data.get("claims")), source_ids)

    patent_count = check_patents(report, data.get("patent_landscape"))
    patent_ids = {
        p.get("id")
        for p in as_list((data.get("patent_landscape") or {}).get("patents"))
        if isinstance(p, dict) and isinstance(p.get("id"), str)
    }

    check_prior_art(report, data.get("prior_art"), source_ids, patent_ids)
    check_novelty(report, data.get("novelty"), source_ids, verdict)
    check_evidence_plan(report, data.get("evidence_plan"))
    check_license(report, data.get("license_fTO"))
    check_publication(report, data.get("publication_path"))

    limitations = [x for x in iter_text(as_list(data.get("limitations"))) if x.strip()]
    if len(limitations) < 3:
        report.add(FAIL, "limitations", f"{len(limitations)} limitation(s), at least 3 required")
    else:
        report.add(PASS, "limitations", f"{len(limitations)} limitations")

    query_count = len(as_list((data.get("patent_landscape") or {}).get("search_queries")))
    report.add(
        PASS,
        "counts",
        f"sources={len(sources)} claims={claim_count} patents={patent_count} queries={query_count}",
    )
    return report


def render_text(report: Report, data: dict[str, Any], strict: bool) -> int:
    counts = report.summary()
    print(f"dossier: {report.path}")
    print(f"repo:    {data.get('repo', '?')}")
    print(f"verdict: {data.get('verdict', '?')}")
    for check in report.checks:
        print(f"[{check['status']}] {check['id']}: {check['message']}")
    failed = counts["fail"] > 0 or (strict and counts["not_verified"] > 0)
    result = FAIL if failed else PASS
    print(
        f"RESULT: {result} (fail={counts['fail']}, "
        f"not_verified={counts['not_verified']}, pass={counts['pass']})"
    )
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="+", type=Path, help="dossier .yaml/.yml/.json files")
    parser.add_argument(
        "--min-sources",
        type=int,
        default=10,
        help="minimum number of sources per dossier (default: 10)",
    )
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat NOT_VERIFIED as failure (useful before publication)",
    )
    args = parser.parse_args(argv)

    exit_code = 0
    results = []
    for path in args.files:
        try:
            data = load_dossier(path)
        except (OSError, DossierError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            exit_code = 2
            continue
        report = validate(data, path, args.min_sources)
        counts = report.summary()
        failed = counts["fail"] > 0 or (args.strict and counts["not_verified"] > 0)
        if failed:
            exit_code = max(exit_code, 1)
        if args.json:
            results.append(
                {
                    "file": str(path),
                    "repo": data.get("repo"),
                    "verdict": data.get("verdict"),
                    "result": FAIL if failed else PASS,
                    "counts": counts,
                    "checks": report.checks,
                }
            )
        else:
            render_text(report, data, args.strict)
            print()
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
