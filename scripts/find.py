"""Look up design methods by task, effect, or original note number."""
import argparse
import re
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1] / "references"
INDEX = ROOT / "逐条索引.md"
SECTIONS = {
    "layout": "版式与焦点", "image": "图像与空间", "structure": "结构与路径",
    "data": "数据与比较", "transitions": "平滑与转场", "motion": "运动与节奏",
}

# Ordered starting points when the user knows the task but not the effect name.
SCENES = {
    "个人简介 自我介绍 人物介绍 团队介绍 嘉宾介绍": ("图文穿插", "虚实对焦", "图文联动", "时间轴推进"),
    "封面 开场 片头": ("大字压图", "文字镂空", "字内穿越", "圆窗揭幕"),
    "目录 章节 章节页 导航": ("章节数字导航", "手风琴展开", "图文联动", "总览与局部变焦"),
    "作品集 作品展示 画廊": ("卡片展开满版", "等距作品画廊", "手风琴展开", "局部放大镜"),
    "产品介绍 产品演示 发布会": ("主体出框", "拆分组装", "局部放大镜", "布局重排"),
    "原理 教学 科普 实验": ("多状态平滑", "拆分组装", "滑动裁切对照", "分层视差"),
    "答辩 研究汇报 论文 学术汇报": ("同尺度小多图", "表格分级", "分步呈现", "分类连线"),
    "数据分析 数据展示 图表": ("同尺度小多图", "等基线比例条", "图表逐项生长", "表格分级"),
    "前后对比 改造前后 对比页": ("滑动裁切对照", "固定版式换图", "对称分屏", "同尺度小多图"),
    "流程 步骤 操作说明": ("分步呈现", "路线生长", "闭环路径", "描边生长"),
    "历程 发展史 项目进度": ("时间轴推进", "弧线与透视时间轴", "路线生长"),
    "转场 换页 过渡页": ("场景接力", "帷幕揭幕", "前景遮挡换景", "总览与局部变焦"),
    "结尾 结尾页 封底 收尾 总结页": ("倒序回放", "总览与局部变焦", "扫光揭示", "大字压图"),
}
SUGGESTIONS = {word: items for names, items in SCENES.items() for word in names.split()}


class Method(NamedTuple):
    section: str
    name: str
    guide: str
    action: str
    check: str
    notes: list


def entries():
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| \d+ \|", line):
            number, note, tip = (part.strip() for part in line.strip("|").split("|"))
            yield int(number), note, tip


def methods(section=None):
    for slug, category in SECTIONS.items():
        if section and section not in (slug, category):
            continue
        text = (ROOT / "methods" / (slug + ".md")).read_text(encoding="utf-8")
        for block in text.split("\n### ")[1:]:
            name, guide = re.match(r"\[(.+?)\]\(\.\./(.+?)\)", block).groups()
            action, check = re.findall(r"^\*\*(?:做法|验收)\*\*\s*(.+)$", block, re.M)
            notes = [(int(i), raw, tip.replace("](../", "](", 1))
                     for i, raw, tip in re.findall(r"<!-- ref:(\d+) -->\n- (.+)\n  - (.+)", block)]
            yield Method(slug, name, guide, action, check, notes)


def plain(text):
    return re.sub(r"\]\([^)]+\)", " ", text).casefold()


def search(terms, section=None, details=False):
    ids, words = set(), []
    for term in terms:
        for token in re.split(r"[，、,\s]+", term.strip()):
            match = re.fullmatch(r"第?(\d+)集?", token)
            if match:
                ids.add(int(match[1]))
            elif token:
                words.append(token.casefold())
    # Keep the original numerical lookup for existing users and saved commands.
    if ids:
        allowed = {n for m in methods(section) for n, _, _ in m.notes} if section else ids
        for n, raw, tip in entries():
            if n in ids & allowed and all(w in plain(raw + " " + tip) for w in words):
                yield f"{n}  {raw}  →  " + tip.replace("](", "](references/", 1)
        return

    hits = []
    for m in methods(section):
        summary = " ".join([SECTIONS[m.section], m.name, m.action, m.check])
        content = plain(summary + " " + " ".join(raw + " " + tip for _, raw, tip in m.notes))
        if not all(w in content or m.name in SUGGESTIONS.get(w, ()) for w in words):
            continue
        score = 0
        for word in words:
            choices = SUGGESTIONS.get(word, ())
            if word == m.name:
                score += 8
            elif m.name in choices:
                score += 7 - choices.index(m.name)
            else:
                score += 2 if word in m.name else int(word in summary)
        result = (f"【{SECTIONS[m.section]}】{m.name}  →  references/{m.guide}\n"
                  f"  做法  {m.action}\n  验收  {m.check}")
        if details:
            for _, raw, tip in m.notes:
                result += f"\n  原记录  {raw}\n  应用建议  " + tip.replace("](", "](references/", 1)
        hits.append((score, result))
    for _, result in sorted(hits, key=lambda item: -item[0]):
        yield result


def main():
    parser = argparse.ArgumentParser(description="按设计问题或效果查方法，多关键词取交集。")
    parser.add_argument("terms", nargs="*", help="如 视差 或 卡片 高亮")
    parser.add_argument("--section", choices=[*SECTIONS, *SECTIONS.values()], help="只查一个分类")
    parser.add_argument("--details", action="store_true", help="附原记录、参数与应用建议")
    parser.add_argument("--scenes", action="store_true", help="列出常用制作场景与推荐方法")
    parser.add_argument("--limit", type=int, default=8, help="最多显示的方法数")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit 必须为正数")
    if args.scenes:
        for names, items in SCENES.items():
            print(names.replace(" ", " / ") + "  →  " + "、".join(items))
        return
    if not args.terms and not args.details:
        for slug, label in SECTIONS.items():
            if args.section and args.section not in (slug, label):
                continue
            names = [m.name for m in methods(slug)]
            print(f"{label} ({slug}) · {len(names)} 种\n  " + "、".join(names))
        return
    results = list(search(args.terms, args.section, args.details))
    if not results:
        parser.exit(1, "未命中。可减少关键词，或运行 python scripts/find.py 查看分类。\n")
    print("\n".join(results[:args.limit]))
    if len(results) > args.limit:
        print(f"共 {len(results)} 条，可用 --limit 调整显示数。")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
