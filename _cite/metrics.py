"""
citation numbers for the website, refreshed automatically by GitHub Actions.

writes:
  _data/metrics.yaml          lab totals (citations, h-index, i10-index)    daily
  _data/paper_citations.yaml  "cited by" count for each paper               daily
  _data/member_metrics.yaml   totals for each team member with a Scholar ID weekly

uses Google Scholar (via SerpApi) when GOOGLE_SCHOLAR_API_KEY is set, and
OpenAlex (free, no key) otherwise or for anything Scholar can't match.
keeps the previous numbers if every source fails. stays well inside SerpApi's
free monthly quota (about 2 lookups a day + 1 per member a week).
"""

import json
import os
import re
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data"
METRICS = DATA / "metrics.yaml"
PAPERS = DATA / "paper_citations.yaml"
MEMBERS = DATA / "member_metrics.yaml"
CITATIONS = DATA / "citations.yaml"
TEAM = ROOT / "_team"

PI_ORCID = "0000-0001-9458-6062"
PI_SCHOLAR = "aVP_G7oAAAAJ"
KEY = os.environ.get("GOOGLE_SCHOLAR_API_KEY", "").strip()
TODAY = date.today()
HEADER = "# DO NOT EDIT, GENERATED AUTOMATICALLY by _cite/metrics.py\n"


def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "metai-lab-website"})
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.load(response)


def load(path):
    return (yaml.safe_load(path.read_text()) or {}) if path.exists() else {}


def save(path, data):
    path.write_text(HEADER + yaml.dump(data, sort_keys=False, allow_unicode=True))


def norm(title):
    return re.sub(r"[^a-z0-9]+", "", str(title).lower())


def scholar_id(value):
    value = str(value or "").strip()
    match = re.search(r"user=([\w-]+)", value)
    if match:
        return match.group(1)
    return value if re.fullmatch(r"[\w-]{8,16}", value) else ""


# ---------- sources ----------

def scholar_author(author_id, with_articles=False):
    """totals (and optionally all articles) for a Scholar profile"""
    params = {"engine": "google_scholar_author", "author_id": author_id, "api_key": KEY, "num": 100}
    data = get_json("https://serpapi.com/search.json?" + urllib.parse.urlencode(params))
    table = data["cited_by"]["table"]
    values = {list(row)[0]: list(row.values())[0]["all"] for row in table}
    totals = {
        "citations": int(values["citations"]),
        "h_index": int(values["h_index"]),
        "i10_index": int(values.get("i10_index", 0)),
        "source": "Google Scholar",
    }
    articles = data.get("articles", []) if with_articles else []
    if with_articles and len(articles) >= 100:
        params["start"] = 100
        more = get_json("https://serpapi.com/search.json?" + urllib.parse.urlencode(params))
        articles += more.get("articles", [])
    return totals, articles


def openalex_author(orcid):
    data = get_json(f"https://api.openalex.org/authors/orcid:{orcid}")
    return {
        "citations": int(data["cited_by_count"]),
        "h_index": int(data["summary_stats"]["h_index"]),
        "i10_index": int(data["summary_stats"].get("i10_index", 0)),
        "source": "OpenAlex",
    }


def openalex_counts(dois):
    counts = {}
    for start in range(0, len(dois), 40):
        batch = dois[start : start + 40]
        query = urllib.parse.quote("doi:" + "|".join(batch), safe=":|/")
        data = get_json(f"https://api.openalex.org/works?filter={query}&per-page=50&select=doi,cited_by_count")
        for work in data.get("results", []):
            doi = str(work.get("doi", "")).lower().replace("https://doi.org/", "")
            counts[doi] = int(work.get("cited_by_count", 0))
    return counts


def crossref_counts(dois):
    counts = {}
    for doi in dois:
        try:
            data = get_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}")
            counts[doi] = int(data["message"].get("is-referenced-by-count", 0))
        except Exception:
            pass
    return counts


# ---------- jobs ----------

def update_lab_and_papers():
    old = load(METRICS)
    fresh = str(old.get("updated", "")) == TODAY.isoformat()
    # once a day; but if a Scholar key is available and today's numbers came
    # from the fallback, try Scholar again
    if fresh and (not KEY or old.get("source") == "Google Scholar"):
        print("lab metrics already updated today")
        return

    citations = yaml.safe_load(CITATIONS.read_text()) or []
    totals, articles = None, []

    if KEY:
        try:
            totals, articles = scholar_author(PI_SCHOLAR, with_articles=True)
        except Exception as error:
            print(f"Google Scholar failed: {error}")
    if totals is None:
        try:
            totals = openalex_author(PI_ORCID)
        except Exception as error:
            print(f"OpenAlex failed: {error}")

    if totals:
        totals["updated"] = TODAY.isoformat()
        save(METRICS, totals)
        print(totals)

    # per-paper counts: Scholar by title, OpenAlex by DOI for the rest
    by_title = {norm(a.get("title", "")): (a.get("cited_by") or {}).get("value") for a in articles}
    counts, sources = {}, set()
    for citation in citations:
        _id = str(citation.get("id", ""))
        value = by_title.get(norm(citation.get("title", "")))
        if value is not None:
            counts[_id] = int(value or 0)
            sources.add("Google Scholar")

    missing = [str(c.get("id", ""))[4:].lower() for c in citations
               if str(c.get("id", "")).startswith("doi:") and str(c.get("id", "")) not in counts]
    if missing:
        try:
            found = openalex_counts(missing)
            for citation in citations:
                _id = str(citation.get("id", ""))
                doi = _id[4:].lower()
                if _id not in counts and doi in found:
                    counts[_id] = found[doi]
                    sources.add("OpenAlex")
        except Exception as error:
            print(f"OpenAlex paper counts failed: {error}")

    missing = [str(c.get("id", ""))[4:].lower() for c in citations
               if str(c.get("id", "")).startswith("doi:") and str(c.get("id", "")) not in counts]
    if missing:
        found = crossref_counts(missing)
        for citation in citations:
            _id = str(citation.get("id", ""))
            if _id not in counts and _id[4:].lower() in found:
                counts[_id] = found[_id[4:].lower()]
                sources.add("Crossref")

    if counts:
        save(PAPERS, {"source": " + ".join(sorted(sources)), "updated": TODAY.isoformat(), "counts": counts})
        print(f"{len(counts)} paper counts saved")


def update_members():
    old = load(MEMBERS)
    last = str(old.get("updated", ""))
    weekly_due = not last or date.fromisoformat(last) <= TODAY - timedelta(days=7)

    members = dict(old.get("members", {}))
    for path in sorted(TEAM.glob("*.md")):
        text = path.read_text()
        front = yaml.safe_load(text.split("---")[1]) if text.startswith("---") else {}
        links = (front or {}).get("links") or {}
        slug = path.stem
        # skip placeholder entries (role like "postdoc++")
        if "+" in str((front or {}).get("role", "")):
            members.pop(slug, None)
            continue
        sid = scholar_id(links.get("google-scholar"))
        orcid = str(links.get("orcid") or "").strip()
        if not sid and not orcid:
            continue
        # refresh everyone weekly; new members (or ones only found via the
        # fallback while a Scholar key is now available) straight away
        current = members.get(slug, {})
        upgrade = KEY and sid and current.get("source") != "Google Scholar"
        if not weekly_due and current and not upgrade:
            continue
        result = None
        if KEY and sid:
            try:
                result, _ = scholar_author(sid)
            except Exception as error:
                print(f"Scholar failed for {slug}: {error}")
        if result is None and orcid:
            try:
                result = openalex_author(orcid)
            except Exception as error:
                print(f"OpenAlex failed for {slug}: {error}")
        if result:
            members[slug] = result
            print(slug, result)

    save(MEMBERS, {"updated": TODAY.isoformat() if weekly_due else last, "members": members})


if __name__ == "__main__":
    update_lab_and_papers()
    update_members()
