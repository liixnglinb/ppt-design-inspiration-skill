"""Search the Markdown index without loading the whole catalog into the agent."""
import argparse
import re
import sys
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "references" / "逐条索引.md"


def entries():
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| \d+ \|", line):
            number, note, tip = (part.strip() for part in line.strip("|").split("|"))
            yield int(number), note, tip


def search(terms):
    ids, words = set(), []
    for term in terms:
        for token in re.split(r"[，、,\s]+", term.strip()):
            match = re.fullmatch(r"第?(\d+)集?", token)
            if match:
                ids.add(int(match[1]))
            elif token:
                words.append(token.casefold())
    for number, note, tip in entries():
        body = re.sub(r"\]\([^)]+\)", " ", note + " " + tip).casefold()
        if ids and number not in ids:
            continue
        if (ids or words) and all(word in body for word in words):
            tip = tip.replace("](", "](references/", 1)
            yield f"{number}  {note}  →  {tip}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="集号取并集，关键词取交集。例：第149集 287")
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit 必须为正数")
    results = list(search(args.terms))
    sys.stdout.reconfigure(encoding="utf-8")
    for line in results[:args.limit]:
        print(line)
    if not results:
        print("未命中。可改用单个关键词或 1–287 的集号，也可按 SKILL.md 的主题表查指南。")
        sys.exit(1)
    if len(results) > args.limit:
        print(f"共 {len(results)} 条，可用 --limit 调整显示数。")
