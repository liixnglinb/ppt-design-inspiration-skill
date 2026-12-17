<div align="center">

[简体中文](README.md)　·　English

# PPT Design Inspiration

**An agent skill for explaining ideas through motion in PowerPoint.**

The agent selects from **92 methods across 6 categories** to design editable slides, from the opening image to the final transition.

[Download the skill](https://github.com/liixnglinb/ppt-design-inspiration-skill/archive/refs/heads/main.zip)　 · 　[Download the demo deck](https://github.com/liixnglinb/ppt-design-inspiration-skill/raw/refs/heads/main/assets/parallax.pptx)　 · 　[Browse the methods](references/methods.md)

<a href="references/creative.md"><img src=".github/preview/parallax.gif" width="740" alt="An aperture opens onto a mountain lake. A pine moves past the moon while the mountains barely shift."></a>

**Why does the moon follow me?**　·　8 editable slides　·　Excerpt from PowerPoint playback

</div>

## Watch the moon, then the trees

Open the [sample deck](assets/parallax.pptx) in a version of PowerPoint that supports Morph. Start the slide show from the beginning. On slides 2–3, a nearby pine moves 780 pixels across a simulated 1280-pixel scene. A snowy peak moves just 66 pixels. The moon stays put.

| Slide 4 · Separate the layers | Slide 6 · Explain the geometry |
| :--- | :--- |
| ![The moon, ridge and pine separated into layers](.github/preview/layers.png) | ![Two lines of sight converge on a distant target](.github/preview/angle.png) |
| The same objects reappear beside their measured displacement. | The observer travels the same distance. As the target recedes, the angle between the sight lines shrinks. |

The sequence combines an aperture reveal, parallax, an exploded view, and multi-stage Morph. The [walkthrough](references/creative.md) includes object names, timings, and the math behind the aperture. The reference notes and demo slides are in Chinese. You can request a deck in English.

## Install in Codex

For a first installation, run this command in your terminal.

```sh
git clone https://github.com/liixnglinb/ppt-design-inspiration-skill.git "$HOME/.codex/skills/ppt-design-inspiration"
```

Alternatively, [download the ZIP](https://github.com/liixnglinb/ppt-design-inspiration-skill/archive/refs/heads/main.zip), rename the extracted folder containing `SKILL.md` to `ppt-design-inspiration`, and place it in your agent’s skills directory. Restart Codex and try this in a new conversation with a photo attached.

> Use $ppt-design-inspiration to make four editable slides in English for a photography club. Show how cropping changes the story of my train station photo. Let the audience guess what is happening before revealing the full frame. Include a playback preview.

You can leave the technique selection to the agent. For this photo, it could keep the traveler still while the frame reveals the people waving goodbye on one side, then the arriving train on the other. For a static handout, it could show both crops side by side.

## Find a method for each part of the deck

The [method library](references/methods.md) groups variations by their main operation and how the result is checked. A change of subject, color, or timing alone counts as a variation. Each method includes instructions, a visual check, and expandable notes.

| Category | Methods | Example |
| --- | ---: | --- |
| [Layout and focus](references/methods/layout.md) | 18 | Align landmarks and slide a crop boundary across two photos. |
| [Images and depth](references/methods/image.md) | 15 | Give near and distant layers different travel distances. |
| [Structure and paths](references/methods/structure.md) | 12 | Move from a timeline to one milestone and back. |
| [Data and comparisons](references/methods/data.md) | 14 | Use common scales across small multiples. |
| [Morph and transitions](references/methods/transitions.md) | 15 | Separate components along their mounting axes and reassemble them. |
| [Motion and timing](references/methods/motion.md) | 18 | Move a rotation pivot using a transparent spacer. |

## Local tools

Run these commands from the repository root with Python 3.9 or later. The scripts use only the standard library. Use `--scenes` for common tasks. The examples below look up a personal introduction, product transitions, and parallax.

```sh
python scripts/find.py
python scripts/find.py --scenes
python scripts/find.py 个人简介 --limit 3
python scripts/find.py 产品演示 --section transitions
python scripts/find.py 视差 --details
python scripts/pptx.py check assets/parallax.pptx --moves "3:!!近松" "3:!!雪山"
python -m unittest discover -s tests
```

The [Morph helper](references/motion.md#morph) can add transitions to prepared slides and check changes in object bounds. Creating a deck, exporting video, and verifying actual playback depend on the agent’s tools. Inspect the transitions in the intended player to catch clipping, timing, and layering issues.

## Source notes

This project developed the classification, instructions, verification criteria, and demo. The [method library](references/methods.md) preserves the existing study notes on RonniePPT’s 《PPT设计灵感》 alongside the project’s application tips.
