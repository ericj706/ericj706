#!/usr/bin/env python3
"""Render the GitHub contribution calendar as a static SVG of grass tufts."""

import calendar
import json
import os
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen


QUERY = """
query ContributionLawn($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""

LEVELS = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}

TITLE = "JeongWoo's Lawn"
# Lift the darker GitHub greens so low-activity days still read against the card.
GREENS = ("#26753b", "#34934c", "#44b256", "#56d364")
WIDTH = 1184
HEIGHT = 392
FIRST_WEEK_X = 89
FIRST_ROW_Y = 124
ROW_STEP = 34
TUFT_SCALE = 1.6
FOOTER_Y = HEIGHT - 21
OUTPUT = Path(__file__).resolve().parents[1] / "profile-3d-contrib" / "profile-lawn.svg"

GRASS = """
<path id="soil" d="M-3.6 0a3.6 1.5 0 1 0 7.2 0a3.6 1.5 0 1 0-7.2 0Z"/>
<g id="soil-bed">
  <path fill="#836448" d="M-9.7 1.1C-9.7-.5-6-1.9-2.5-1.6C0-2.6 4.1-2.4 5.8-1.7C8-1.3 9.7-.1 9.6 1.1C9.4 2.7 6 3.8 2.9 3.65C.2 4.72-4.8 4.12-7.8 3.13C-9 2.7-9.7 2-9.7 1.1Z"/>
  <path fill="#cbaa84" d="M-9.5.5C-9.1-.88-6-2.35-2.4-2.05C0-2.95 3.8-2.95 5.9-2.17C8-1.78 9.4-.73 9.4.43C9.3 1.9 5.9 3.06 2.8 2.82C.2 3.9-4.7 3.4-7.7 2.5C-8.9 2.05-9.6 1.35-9.5.5Z"/>
  <path fill="#e9cead" opacity=".63" d="M-8.4.4C-7.9-.6-6.6-.9-5.7-.9C-6-.3-7.2.6-8.4.4Z"/>
  <ellipse cx="-5.1" cy="1.55" rx=".6" ry=".34" fill="#896647" opacity=".76"/>
  <ellipse cx="5.8" cy="1.1" rx=".64" ry=".36" fill="#896647" opacity=".73"/>
  <ellipse cx="3.3" cy="2" rx=".43" ry=".3" fill="#f0d6b3" opacity=".8"/>
</g>
<g id="tuft">
  <ellipse cy="0.5" rx="6.3" ry="1.6" opacity=".31"/>
  <path opacity=".69" d="M-.6 .4C-2-3.8-4.2-7.4-7.6-8.5C-4.2-8.7-1.3-5.7.9.2Z"/>
  <path opacity=".76" d="M.4.4C1.8-4.1 4.6-6.7 7.7-7.3C4.8-5.4 3.2-2.7 2.1.2Z"/>
  <path opacity=".83" d="M-1.1.4C-1.4-4.3-2.8-9.2-4.8-11.1C-1.7-10.4.3-6.6.7.3Z"/>
  <path d="M-.7.4C.2-3.9 1-9-.5-13.3C2.4-11.2 3.1-5.1 1.1.4Z"/>
</g>
<path id="blade" d="M.6.3C2-3.3 3.4-8 3.1-11.3C4.8-8.6 4.3-4.2 2.3.4Z" opacity=".89"/>
""".strip()


@dataclass(frozen=True)
class Day:
    date: date
    count: int
    level: int


def fetch_days(login: str, token: str) -> list[Day]:
    request = Request(
        os.environ.get("GITHUB_GRAPHQL_URL", "https://api.github.com/graphql"),
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "github-contribution-lawn",
        },
    )
    with urlopen(request, timeout=20) as response:
        payload = json.load(response)

    if payload.get("errors"):
        details = "\n".join(error["message"] for error in payload["errors"])
        raise ValueError(f"GitHub GraphQL returned errors:\n{details}")

    user = payload.get("data", {}).get("user")
    if not user:
        raise ValueError(f"GitHub did not return a user for {login!r}.")

    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [
        Day(
            date.fromisoformat(item["date"]),
            item["contributionCount"],
            LEVELS[item["contributionLevel"]],
        )
        for week in weeks
        for item in week["contributionDays"]
    ]


def render_lawn(days: list[Day]) -> str:
    if not days:
        raise ValueError("GitHub returned an empty contribution calendar.")

    days = sorted(days, key=lambda day: day.date)
    first, last = days[0].date, days[-1].date
    span = (last - first).days + 1
    if len(days) != span or len({day.date for day in days}) != span:
        raise ValueError("The contribution calendar has missing or duplicate dates.")

    first_weekday = (first.weekday() + 1) % 7
    last_week = (first_weekday + span - 1) // 7
    week_step = 1051 / max(52, last_week)
    total = sum(day.count for day in days)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {WIDTH} {HEIGHT}" '
        f'width="{WIDTH}" height="{HEIGHT}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{TITLE}</title>',
        f'<desc id="desc">{total:,} contributions from {first} to {last}. '
        'Each grass tuft represents one active day. Brighter grass means more contributions.</desc>',
        f"<defs>\n{GRASS}\n</defs>",
        f'<rect x=".5" y=".5" width="{WIDTH - 1}" height="{HEIGHT - 1}" '
        'rx="17" fill="#0d1117" stroke="#30363d"/>',
        '<g font-family="system-ui, -apple-system, Segoe UI, sans-serif">',
        '<text x="33" y="43" fill="#e6edf3" font-size="25" '
        f'font-weight="650">{TITLE}</text>',
        f'<text x="{WIDTH - 33}" y="42" text-anchor="end" fill="#e6edf3" '
        f'font-size="16" font-weight="600">{total:,} contributions</text>',
        '<g fill="#9ba5ae" font-size="13">',
    ]

    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        elements.append(f'<text x="33" y="{FIRST_ROW_Y + row * ROW_STEP + 4}">{label}</text>')
    for offset, day in enumerate(days):
        if offset == 0 or day.date.day == 1:
            week = (offset + first_weekday) // 7
            x = FIRST_WEEK_X + week * week_step
            month = calendar.month_abbr[day.date.month]
            elements.append(f'<text x="{x - 3:.1f}" y="87">{month}</text>')

    elements.extend(("</g>", '<g fill="#263330">'))
    for offset, day in enumerate(days):
        week, row = divmod(offset + first_weekday, 7)
        x = FIRST_WEEK_X + week * week_step + row * 1.6
        y = FIRST_ROW_Y + row * ROW_STEP

        if day.level == 0:
            elements.append(f'<use xlink:href="#soil" x="{x:.1f}" y="{y}"/>')
            continue

        elements.append(f'<use xlink:href="#soil-bed" x="{x:.1f}" y="{y}"/>')
        color = GREENS[day.level - 1]
        height_scale = TUFT_SCALE * (.76 + .12 * day.level + .004 * min(day.count, 30))
        tilt = -1 if (week + row) % 3 == 0 else 1
        extra_blade = '<use xlink:href="#blade"/>' if day.level >= 3 else ""
        elements.append(
            f'<g fill="{color}" transform="translate({x:.1f} {y}) '
            f'scale({tilt * TUFT_SCALE:.1f} {height_scale:.2f})">'
            f"<title>{day.date} · {day.count} {'contribution' if day.count == 1 else 'contributions'}</title>"
            f'<use xlink:href="#tuft"/>{extra_blade}</g>'
        )

    elements.extend(
        (
            "</g>",
            f'<path d="M33 {FOOTER_Y - 28}H{WIDTH - 33}" stroke="#21262d"/>',
            f'<text x="33" y="{FOOTER_Y}" fill="#9ba5ae" font-size="12">{first} – {last}</text>',
            '<g fill="#9ba5ae" font-size="12">',
            f'<text x="994" y="{FOOTER_Y}">Less</text>',
            f'<text x="1137" y="{FOOTER_Y}">More</text>',
            "</g>",
        )
    )
    for index, color in enumerate(GREENS):
        x = 1037 + 27 * index
        elements.append(
            f'<use xlink:href="#tuft" fill="{color}" '
            f'transform="translate({x} {FOOTER_Y}) scale({TUFT_SCALE} {TUFT_SCALE})"/>'
        )

    elements.extend(("</g>", "</svg>"))
    return "\n".join(elements) + "\n"


def main() -> None:
    days = fetch_days(os.environ["GITHUB_REPOSITORY_OWNER"], os.environ["GITHUB_TOKEN"])
    svg = render_lawn(days)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
