"""Rewrite README.md with last week's top Stack Overflow questions per tag.

README.md holds marker pairs such as `<!-- python starts -->...<!-- python ends -->`;
everything between a pair is replaced, the rest of the file is left alone.
"""

import html
import re
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path
from typing import Any

import requests

API_URL = "https://api.stackexchange.com/2.3/questions"
TAGS = ("sql", "python", "r")
QUESTIONS_PER_TAG = 5
README = Path(__file__).resolve().parent / "README.md"


def last_week(today: date) -> tuple[int, int]:
    """Unix timestamps for the 7 full days before `today` (UTC)."""
    end = datetime.combine(today, time.min, tzinfo=UTC)
    start = end - timedelta(days=7)
    return int(start.timestamp()), int(end.timestamp())


def fetch_top_questions(
    tag: str, start: int, end: int, limit: int = QUESTIONS_PER_TAG
) -> list[dict[str, Any]]:
    """The highest-voted questions with `tag` created between start and end.

    Downvoted questions are left out (`min` filters on the sort field, the score).
    """
    params: dict[str, str | int] = {
        "site": "stackoverflow",
        "tagged": tag,
        "fromdate": start,
        "todate": end,
        "sort": "votes",
        "order": "desc",
        "min": 0,
        "pagesize": limit,
    }
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()["items"]


def format_question(question: dict[str, Any]) -> str:
    """One markdown list item: '* [Title](link) - 3 votes'."""
    # The API returns HTML-escaped titles ('doesn&#39;t'); brackets would
    # break the markdown link.
    title = html.unescape(question["title"])
    title = title.replace("[", r"\[").replace("]", r"\]")
    score = question["score"]
    votes = "vote" if abs(score) == 1 else "votes"
    return f"* [{title}]({question['link']}) - {score} {votes}"


def replace_section(readme: str, marker: str, content: str) -> str:
    """Replace what sits between `<!-- marker starts -->` and `<!-- marker ends -->`."""
    start, end = f"<!-- {marker} starts -->", f"<!-- {marker} ends -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(readme):
        raise ValueError(f"README.md has no '{start}' ... '{end}' section")
    # A function as replacement, so backslashes in titles are not read as
    # regex escapes.
    return pattern.sub(lambda _: start + content + end, readme)


def build_readme(readme: str, today: date) -> str:
    """Return the README with the date and every tag section refreshed."""
    start, end = last_week(today)
    readme = replace_section(readme, "date", today.isoformat())
    for tag in TAGS:
        questions = fetch_top_questions(tag, start, end)
        lines = [format_question(q) for q in questions] or ["*No questions.*"]
        readme = replace_section(readme, tag, "\n" + "\n".join(lines) + "\n")
    return readme


def main() -> None:
    readme = README.read_text(encoding="utf-8")
    README.write_text(build_readme(readme, datetime.now(UTC).date()), encoding="utf-8")


if __name__ == "__main__":
    main()
