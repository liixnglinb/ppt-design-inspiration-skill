"""Inspect a PPTX or add explicit by-object Morph transitions to a new copy."""
import argparse
import posixpath
import sys
from pathlib import Path
from urllib.parse import unquote
from xml.dom import minidom
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
M = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
NS = dict(p=P, r=R, a=A, c=C, m=M)


def slide_paths(package):
    doc = ET.fromstring(package.read("ppt/presentation.xml"))
    rels = ET.fromstring(package.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels
               if r.get("Type") == R + "/slide" and r.get("TargetMode") != "External"}
    paths = []
    for slide in doc.findall("p:sldIdLst/p:sldId", NS):
        target = targets[slide.attrib[f"{{{R}}}id"]]
        path = posixpath.normpath(posixpath.join("/ppt", unquote(target))).lstrip("/")
        if path in paths:
            raise ValueError(f"Repeated slide part: {path}")
        package.getinfo(path)
        paths.append(path)
    if not paths:
        raise ValueError("No slides found. Use a transitional OOXML PPTX.")
    return paths


def markers(root):
    names = {}
    for shape in root.findall("p:cSld/p:spTree/*", NS):
        kind = shape.tag.split("}")[-1]
        props = shape.find("./*/p:cNvPr", NS)
        if props is None:
            continue
        name = props.get("name", "")
        if name.startswith("!!"):
            if not name[2:].strip() or name in names:
                raise ValueError(f"Invalid or duplicate Morph name: {name}")
            names[name] = (kind, shape)
    return names


def pairs(before, after):
    return sorted(k for k in before if before[k][0] in ("sp", "pic")
                  and k in after and before[k][0] == after[k][0])


def bounds(shape):
    transform = shape.find("p:spPr/a:xfrm", NS)
    if transform is not None:
        offset, extent = transform.find("a:off", NS), transform.find("a:ext", NS)
        if offset is not None and extent is not None:
            return tuple(int(v) for v in (offset.attrib["x"], offset.attrib["y"],
                                          extent.attrib["cx"], extent.attrib["cy"]))
    raise ValueError("Missing explicit position or size")


def check_move(page, name, previous, current, common):
    if name not in common:
        raise ValueError(f"Slide {page}: missing matched shape or picture {name}")
    before, after = bounds(previous[name][1]), bounds(current[name][1])
    if before == after:
        raise ValueError(f"Slide {page}: unchanged position and size for {name}")
    # Office drawing units (914400 EMU/in) expressed at 96 pixels/in.
    delta = " ".join(f"{key}={(b-a)/9525:+.2f}" for key, a, b in
                     zip(("dx", "dy", "dw", "dh"), before, after))
    print(f"  {page-1}->{page} {name} {delta} px")


def transition(xml, ms):
    # Keep prefixes in mc:Requires, extension elements and QName attributes intact.
    dom = minidom.parseString(xml)
    fragment = minidom.parseString(f"""
    <mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:p="{P}" xmlns:p159="{M}" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main">
      <mc:Choice Requires="p159">
        <p:transition spd="slow" p14:dur="{ms}"><p159:morph option="byObject"/></p:transition>
      </mc:Choice>
      <mc:Fallback><p:transition spd="slow"><p:fade/></p:transition></mc:Fallback>
    </mc:AlternateContent>""")
    root = dom.documentElement
    # Transition belongs after cSld/clrMapOvr and before timing/extLst.
    following = next((n for n in root.childNodes if n.nodeType == n.ELEMENT_NODE
                      and n.localName not in ("cSld", "clrMapOvr")), None)
    root.insertBefore(dom.importNode(fragment.documentElement, True), following)
    return dom.toxml(encoding="utf-8")


def run(args):
    if args.source.suffix.lower() != ".pptx":
        raise ValueError("Expected .pptx")
    write = args.command == "morph"
    pages = set(args.to if write else args.expect)
    moves = {}
    if not write:
        for value in args.moves:
            number, _, name = value.partition(":")
            if not number.isdecimal() or not name.startswith("!!") or not name[2:].strip():
                raise ValueError("Expected PAGE:!!name for --moves")
            moves.setdefault(int(number), []).append(name)
        pages.update(moves)
    with ZipFile(args.source) as src:
        if len(src.namelist()) != len(set(src.namelist())):
            raise ValueError("Duplicate package parts")
        if write and any(n.lower().startswith("_xmlsignatures/") for n in src.namelist()):
            raise ValueError("Cannot edit a signed presentation")
        paths = slide_paths(src)
        if any(i < 2 or i > len(paths) for i in pages):
            raise ValueError(f"Morph targets must fall within slides 2–{len(paths)}")
        previous, changes = {}, {}
        for i, path in enumerate(paths, 1):
            xml = src.read(path)
            slide = ET.fromstring(xml)
            if slide.tag != f"{{{P}}}sld":
                raise ValueError(f"Unexpected slide format on page {i}")
            current = markers(slide)
            common = pairs(previous, current)
            has_morph = slide.find(".//p:transition/m:morph", NS) is not None
            if i in pages and write:
                if slide.find(".//p:transition", NS) is not None:
                    raise ValueError(f"Slide {i} already has a transition")
                if not common:
                    raise ValueError(f"Slide {i} needs a shared !! shape or picture with slide {i-1}")
                changes[path] = transition(xml, args.ms)
            elif i in pages and not has_morph:
                raise ValueError(f"Missing Morph on slide {i}")
            if not write:
                texts = sum(any(t.text for t in sp.findall(".//a:t", NS))
                            for sp in slide.findall(".//p:sp", NS))
                counts = [len(slide.findall(".//" + tag, NS)) for tag in ("p:pic", "a:tbl", "c:chart")]
                print(f"{i}: text={texts} pictures={counts[0]} tables={counts[1]} "
                      f"charts={counts[2]} morph={has_morph} pairs={common}")
                for name in moves.get(i, []):
                    check_move(i, name, previous, current, common)
            previous = current
        if write:
            if args.output.suffix.lower() != ".pptx" or not 1 <= args.ms <= 60000:
                raise ValueError("Use a new .pptx path and 1–60000 milliseconds")
            with args.output.open("xb") as file:
                try:
                    with ZipFile(file, "w") as dst:
                        for item in src.infolist():
                            data = changes.get(item.filename)
                            dst.writestr(item, src.read(item) if data is None else data)
                except BaseException:
                    file.close()
                    args.output.unlink()
                    raise
            print(f"Added Morph to {sorted(pages)} in {args.output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="List slide objects and transitions")
    check.add_argument("source", type=Path)
    check.add_argument("--expect", type=int, nargs="+", default=[], help="Required Morph target pages")
    check.add_argument("--moves", nargs="+", default=[], metavar="PAGE:!!name",
                       help="Require Morph and changed position or size for each named object")
    morph = commands.add_parser("morph", help="Add Morph between prepared slides")
    morph.add_argument("source", type=Path)
    morph.add_argument("output", type=Path)
    morph.add_argument("--to", type=int, nargs="+", required=True, help="1-based destination pages")
    morph.add_argument("--ms", type=int, default=800)
    try:
        run(parser.parse_args())
    except (OSError, KeyError, ValueError, BadZipFile, ET.ParseError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
