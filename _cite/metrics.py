"""
fetch citation count and h-index for the home page metrics strip.
uses Google Scholar (via SerpApi) when GOOGLE_SCHOLAR_API_KEY is set,
otherwise OpenAlex (free, no key). keeps the old numbers if both fail.

writes _data/metrics.yaml
"""

import json
import os
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "metrics.yaml"
ORCID = "0000-0001-9458-6062"
SCHOLAR_ID = "aVP_G7oAAAAJ"


def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "metai-lab-website"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def from_scholar(key):
    query = urllib.parse.urlencode(
        {"engine": "google_scholar_author", "author_id": SCHOLAR_ID, "api_key": key}
    )
    data = get_json(f"https://serpapi.com/search.json?{query}")
    table = data["cited_by"]["table"]
    values = {list(row.keys())[0]: list(row.values())[0]["all"] for row in table}
    return {
        "citations": int(values["citations"]),
        "h_index": int(values["h_index"]),
        "i10_index": int(values.get("i10_index", 0)),
        "source": "Google Scholar",
    }


def from_openalex():
    data = get_json(f"https://api.openalex.org/authors/orcid:{ORCID}")
    return {
        "citations": int(data["cited_by_count"]),
        "h_index": int(data["summary_stats"]["h_index"]),
        "i10_index": int(data["summary_stats"].get("i10_index", 0)),
        "source": "OpenAlex",
    }


def main():
    # at most one lookup a day (keeps well inside SerpApi's free monthly quota)
    if OUT.exists():
        old = yaml.safe_load(OUT.read_text()) or {}
        if str(old.get("updated", "")) == date.today().isoformat():
            print("metrics already updated today")
            return

    result = None
    key = os.environ.get("GOOGLE_SCHOLAR_API_KEY", "").strip()
    if key:
        try:
            result = from_scholar(key)
        except Exception as error:
            print(f"Google Scholar failed: {error}")
    if result is None:
        try:
            result = from_openalex()
        except Exception as error:
            print(f"OpenAlex failed: {error}")
    if result is None:
        print("keeping previous metrics")
        return
    result["updated"] = date.today().isoformat()
    OUT.write_text(
        "# DO NOT EDIT, GENERATED AUTOMATICALLY by _cite/metrics.py\n"
        + yaml.dump(result, sort_keys=False)
    )
    print(result)


if __name__ == "__main__":
    main()
