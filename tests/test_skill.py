"""Behavior checks using the bundled, editable presentations."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "assets/focus.pptx"
SCRIPT = ROOT / "scripts/pptx.py"
sys.path.insert(0, str(ROOT / "scripts"))
from find import SECTIONS, SUGGESTIONS, entries, methods, search
from pptx import NS, slide_paths


class LibraryTest(unittest.TestCase):
    def test_index(self):
        rows = list(entries())
        self.assertEqual([i for i, _, _ in rows], list(range(1, 288)))
        self.assertTrue(all(note and tip for _, note, tip in rows))
        self.assertEqual([r.split()[0] for r in search(["第149集、287"])], ["149", "287"])
        self.assertTrue(any(r.startswith("104 ") for r in search(["104", "卡片", "高亮"])))
        self.assertFalse(list(search(["288"])))

    def test_method_coverage(self):
        library = list(methods())
        self.assertEqual(len(library), 92)
        self.assertEqual(len({m.name for m in library}), len(library))
        self.assertTrue(all(m.action and m.check and m.notes for m in library))
        # Every original record, including its wording, parameters and guide link,
        # must be present exactly once, regardless of its new category.
        self.assertEqual(sorted(note for m in library for note in m.notes), list(entries()))
        overview = (ROOT / "references/methods.md").read_text(encoding="utf-8")
        for slug, heading in SECTIONS.items():
            items = list(methods(slug))
            self.assertEqual(items, list(methods(heading)))
            self.assertIn(f"[{heading}](methods/{slug}.md) | {len(items)} |", overview)
            for m in items:
                self.assertIn(f"[{m.name}](methods/{slug}.md#method-{m.notes[0][0]})", overview)
                self.assertIn(m.name, next(search([m.name], slug)))

    def test_search_by_task(self):
        for task, choices in SUGGESTIONS.items():
            matches = list(search([task]))
            for choice, hit in zip(choices, matches):
                self.assertIn("】" + choice + "  →", hit)
            self.assertGreaterEqual(len(matches), len(choices))
        self.assertIn("卡片轮流高亮", next(search(["卡片", "高亮"])))
        self.assertIn("分层视差", next(search(["视差"], "image")))
        self.assertFalse(list(search(["分层视差"], "data")))
        self.assertIn("150%/400%/9999%", next(search(["字内穿越"], details=True)))
        self.assertEqual(len(list(search(["页面卷曲"]))), 1)
        self.assertIn("虚化", next(search(["毛玻璃"], details=True)))

    def test_local_links(self):
        for file in [ROOT / "SKILL.md", *ROOT.glob("README*.md"), *ROOT.glob("references/**/*.md")]:
            body = file.read_text(encoding="utf-8")
            links = re.findall(r"\]\(([^)]+)\)", body)
            links.extend(re.findall(r'<(?:a|img)\s+(?:href|src)="([^"]+)"', body))
            for link in links:
                if "://" in link:
                    continue
                name, _, anchor = link.partition("#")
                target = file.parent / name
                self.assertTrue(target.is_file(), link)
                if anchor:
                    self.assertIn(f'id="{anchor}"', target.read_text(encoding="utf-8"), link)


class PresentationTest(unittest.TestCase):
    def invoke(self, *args, ok=True):
        result = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout.decode("utf-8")

    def test_subject_motion(self):
        deck = ROOT / "assets/parallax.pptx"
        report = self.invoke("check", deck, "--expect", "2", "3", "4", "5", "6", "7", "8",
                             "--moves", "2:!!观测窗", "3:!!近松", "3:!!湖岸与灯火",
                             "3:!!雪山", "6:!!两条视线", "8:!!近松")
        for label in ("!!观测窗 dx=-2745.00", "!!近松 dx=-780.00", "!!湖岸与灯火 dx=-210.00",
                      "!!雪山 dx=-66.00", "!!两条视线 dx=+0.00 dy=-288.00", "!!近松 dx=+780.00"):
            self.assertIn(label, report)
        for invalid in ("3:!!月亮", "3:!!观测窗", "9:!!近松", "!!近松"):
            self.invoke("check", deck, "--moves", invalid, ok=False)

    def test_round_trip_in_presentation_order(self):
        self.invoke("check", SAMPLE, "--expect", "2")
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "起始页.pptx"
            out = Path(tmp) / "演示.pptx"
            with ZipFile(SAMPLE) as src, ZipFile(source, "w") as dst:
                # Reverse the presentation order. The target is now slide1.xml.
                for item in src.infolist():
                    data = src.read(item)
                    if item.filename == "ppt/presentation.xml":
                        doc = ET.fromstring(data)
                        slides = doc.find("p:sldIdLst", NS)
                        slides[:] = list(reversed(slides))
                        data = ET.tostring(doc)
                    dst.writestr(item, data)
            original = source.read_bytes()
            self.invoke("check", source, "--expect", "2", ok=False)
            self.invoke("morph", source, out, "--to", "2", "--ms", "950")
            self.assertEqual(original, source.read_bytes())
            self.invoke("check", out, "--expect", "2")
            with ZipFile(source) as before, ZipFile(out) as after:
                target = slide_paths(before)[1]
                self.assertEqual(before.namelist(), after.namelist())
                self.assertEqual([n for n in before.namelist() if before.read(n) != after.read(n)], [target])
                slide = ET.fromstring(after.read(target))
                self.assertIsNotNone(slide.find(".//p:transition/m:morph", NS))
                self.assertIsNotNone(slide.find(".//p:transition/p:fade", NS))
                self.assertEqual(slide.find(".//p:transition", NS).get(
                    "{http://schemas.microsoft.com/office/powerpoint/2010/main}dur"), "950")
            saved = out.read_bytes()
            self.invoke("morph", source, out, "--to", "2", ok=False)
            self.assertEqual(saved, out.read_bytes())

    def test_invalid_targets_never_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.pptx"
            for target in ("1", "2", "3"):
                # First page, already configured page, nonexistent page.
                self.invoke("morph", SAMPLE, out, "--to", target, ok=False)
                self.assertFalse(out.exists())

    def test_missing_or_ambiguous_pairs(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pptx"
            out = Path(tmp) / "out.pptx"
            for duplicate in (False, True):
                with ZipFile(SAMPLE) as src, ZipFile(source, "w") as dst:
                    target = slide_paths(src)[1]
                    for item in src.infolist():
                        data = src.read(item)
                        if item.filename == target:
                            doc = ET.fromstring(data)
                            doc.remove(doc.find("{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent"))
                            for prop in doc.findall(".//p:cNvPr", NS):
                                if duplicate and prop.get("name") == "Title":
                                    prop.set("name", "!!focus")
                                if not duplicate and prop.get("name") == "!!focus":
                                    prop.set("name", "!!unknown")
                            data = ET.tostring(doc)
                        dst.writestr(item, data)
                self.invoke("morph", source, out, "--to", "2", ok=False)
                self.assertFalse(out.exists())
