#!/usr/bin/env python3
"""Check a JK Desk news.txt before it is published.

Usage: python3 check_news.py news.txt [--date YYYY-MM-DD]

Exits non-zero with a message for every problem, so a scheduled task can fix
the file and run it again.
"""
import argparse
import sys

SECTIONS = ["中国", "国际经济", "科技", "跨境", "商业"]
ITEMS_PER_SECTION = 3
TITLE_MAX_BYTES = 99     # DESK_DIGEST_TITLE_MAX - 1
SUMMARY_MAX_BYTES = 199  # DESK_DIGEST_SUMMARY_MAX - 1
TITLE_MAX_CHARS = 30
SUMMARY_MAX_CHARS = 60


def displayable(ch: str) -> bool:
    """True if the device body font (ASCII + GB2312) can draw the character."""
    if 0x20 <= ord(ch) <= 0x7E:
        return True
    try:
        ch.encode("gb2312")
        return True
    except UnicodeEncodeError:
        return False


def check(text: str, date: str | None) -> list[str]:
    problems = []
    lines = [line.rstrip("\r") for line in text.split("\n")]
    if not lines or lines[0] != "JKNEWS 1":
        return ["第一行必须是 'JKNEWS 1'"]
    fields = {}
    sections: list[tuple[str, list[tuple[str, str]]]] = []
    for number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        if line.startswith("DATE ") or line.startswith("TIME "):
            fields[line[:4]] = line[5:].strip()
        elif line.startswith("@ "):
            sections.append((line[2:].strip(), []))
        elif line.startswith("T "):
            if not sections:
                problems.append(f"第 {number} 行：标题出现在任何分类之前")
                continue
            sections[-1][1].append((line[2:].strip(), ""))
        elif line.startswith("S "):
            if not sections or not sections[-1][1]:
                problems.append(f"第 {number} 行：摘要前面没有标题")
                continue
            title, _ = sections[-1][1][-1]
            sections[-1][1][-1] = (title, line[2:].strip())
        else:
            problems.append(f"第 {number} 行：无法识别：{line[:20]}")

    if date and fields.get("DATE") != date:
        problems.append(f"DATE 应为 {date}，实际为 {fields.get('DATE')}")
    if not fields.get("TIME") or len(fields["TIME"]) != 5 or fields["TIME"][2] != ":":
        problems.append("TIME 需要是 HH:MM 格式")
    names = [name for name, _ in sections]
    if names != SECTIONS:
        problems.append(f"分类必须依次为 {SECTIONS}，实际为 {names}")
    for name, items in sections:
        if len(items) != ITEMS_PER_SECTION:
            problems.append(f"「{name}」需要 {ITEMS_PER_SECTION} 条，实际 {len(items)} 条")
        for title, summary in items:
            if not summary:
                problems.append(f"「{title[:12]}」缺少摘要（S 行）")
            if len(title) > TITLE_MAX_CHARS or len(title.encode()) > TITLE_MAX_BYTES:
                problems.append(f"标题过长（最多 {TITLE_MAX_CHARS} 字）：{title}")
            if len(summary) > SUMMARY_MAX_CHARS or len(summary.encode()) > SUMMARY_MAX_BYTES:
                problems.append(f"摘要过长（最多 {SUMMARY_MAX_CHARS} 字）：{summary}")
            bad = sorted({ch for ch in title + summary if not displayable(ch)})
            if bad:
                problems.append(f"设备字体无法显示这些字符，请换成常用写法：{''.join(bad)}（在「{title[:12]}」）")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--date")
    args = parser.parse_args()
    with open(args.path, encoding="utf-8") as f:
        problems = check(f.read(), args.date)
    for p in problems:
        print("✗", p)
    if problems:
        return 1
    print("✓ news.txt 格式正确")
    return 0


if __name__ == "__main__":
    sys.exit(main())
