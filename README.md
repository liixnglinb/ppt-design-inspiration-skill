<div align="center">

简体中文　·　[English](README.en.md)

# PPT 设计灵感

**让 AI Agent 用画面的变化，讲清一个问题。**

从封面构图到跨页动效，Agent 从 **6 类、92 种方法**中选择合适的做法，交付可编辑的 PPT。

[下载 Skill](https://github.com/liixnglinb/ppt-design-inspiration-skill/archive/refs/heads/main.zip)　 · 　[下载演示 PPTX](https://github.com/liixnglinb/ppt-design-inspiration-skill/raw/refs/heads/main/assets/parallax.pptx)　 · 　[浏览设计方法](references/methods.md)　 · 　[查看技能规则](SKILL.md)

<a href="references/creative.md"><img src=".github/preview/parallax.gif" width="740" alt="圆形观测窗打开，松树从月亮前掠过，远处的雪山只移动了一小段，月亮留在原位"></a>

**《月亮为什么跟着我走？》**　·　8 页可编辑样稿　·　PowerPoint 实际放映节选

</div>

## 先盯住月亮，再看树梢

同一段路，近处的松树从眼前掠过，远处的月亮却像跟着人走。这套演示先让观众亲眼看到差异，再把刚才的风景拆开，解释为什么会这样。

| 第 4 页 · 把风景拆开 | 第 6 页 · 换个角度看 |
| :--- | :--- |
| ![月亮、雪峰与松树分层显示，并标出各自的画面位移](.github/preview/layers.png) | ![俯视图中观察点 A 和 B 保持不变，两条视线在远处相交](.github/preview/angle.png) |
| 在宽 1280 像素的模拟画面中，松树移了 780 像素，雪峰只移了 66 像素。 | 保持脚步之间的距离不变，让目标逐渐远离。两条视线的夹角随之变小。 |

这段演示用了四种方法。**圆窗揭幕**把注意力引向月亮，**分层视差**让远近差异显现，**拆分组装**把景物逐层摊开，最后用**多状态平滑**演示夹角怎样变化。[查看分镜、对象名与时间参数 →](references/creative.md)

## 快速开始

**先看效果**　用支持平滑切换的 PowerPoint 打开[八页样稿](assets/parallax.pptx)，从头放映。想看它怎么做，打开「选择窗格」，对照第 2、3 页的 `!!近松` 和 `!!月亮`。

**安装到 Codex**　在终端运行以下命令，适用于首次安装。已安装的用户请先检查本地改动。

```sh
git clone https://github.com/liixnglinb/ppt-design-inspiration-skill.git "$HOME/.codex/skills/ppt-design-inspiration"
```

也可以[下载 ZIP](https://github.com/liixnglinb/ppt-design-inspiration-skill/archive/refs/heads/main.zip)，把解压后含有 `SKILL.md` 的文件夹改名为 `ppt-design-inspiration`，放进 Agent 的技能目录。重启 Codex，在新对话里试试下面的请求。

> 用 $ppt-design-inspiration 给学校摄影社做 4 页可编辑的 PPT，讲清楚裁切怎样改变一张照片的故事。只用我上传的这张站台照，先让大家猜，再揭晓全景。请附放映预览。

你只需提供材料、听众和交付要求。Agent 会为不同部分查找方法，先做最关键的一段，再检查成品。例如这张站台照可以固定人物，让画框先露出送别的人，再露出进站的车。观众会发现，自己对同一个表情有了两种解读。

## 6 类设计问题，92 种方法

按主要操作和验收方式归类。相同动作换一张照片、换个题材或调整时长，保留为同一方法的不同用法。[打开全部方法速查表 →](references/methods.md)

| 制作环节 | 方法数 | 想让观众看懂什么 | 可以怎么做 |
| --- | ---: | --- | --- |
| [版式与焦点](references/methods/layout.md) | 18 | 改造前后，哪里变了？ | [滑动裁切对照](references/methods/layout.md#method-11)让地标固定，只移动分界线 |
| [图像与空间](references/methods/image.md) | 15 | 远近景物的运动有什么不同？ | [分层视差](references/methods/image.md#method-158)让近景比远景移动得更远 |
| [结构与路径](references/methods/structure.md) | 12 | 历程中的转折在哪里？ | [时间轴推进](references/methods/structure.md#method-1)从全局推近到关键节点 |
| [数据与比较](references/methods/data.md) | 14 | 几组数据能直接比较吗？ | [同尺度小多图](references/methods/data.md#method-219)统一轴范围和类别次序 |
| [平滑与转场](references/methods/transitions.md) | 15 | 产品是怎么装起来的？ | [拆分组装](references/methods/transitions.md#method-8)让零件沿安装方向归位 |
| [运动与节奏](references/methods/motion.md) | 18 | 指针怎样绕指定位置转动？ | [偏轴旋转](references/methods/motion.md#method-18)用透明占位物固定支点 |

每种方法都写明**具体做法和验收条件**。展开方法下的记录，还能查到相关变体、已有参数和操作建议。

只交 PDF、限制页数或必须保留模板时，技能会按限制选择静态对照、构图或页内动画。[看看同一份图书馆数据如何做成简报、通知和现场演示。](references/briefs.md)

<details>
<summary><strong>再试两条提示词</strong>　产品演示与研究答辩</summary>

### 产品演示

> 用 $ppt-design-inspiration 和附件中的零件图做一个 5 页产品演示。让观众看清三个部件怎样配合，装配方向以图纸为准。保留可编辑的编号和标注，手动翻页。

### 研究答辩

> 用 $ppt-design-inspiration 把实验结果整理成一页静态答辩图。三组数据共用尺度，保留单位和样本量。请同时交付可编辑的 PPTX 和 PDF。

</details>

<details>
<summary><strong>本地工具</strong>　检索方法、写入平滑、检查主体位移</summary>

在仓库根目录使用 Python 3.9 或更高版本运行。脚本只依赖标准库。用 `--scenes` 查看常见任务，用 `--section` 限定分类，用 `--details` 展开对应记录。多个关键词须同时命中。

```sh
python scripts/find.py
python scripts/find.py --scenes
python scripts/find.py 个人简介 --limit 3
python scripts/find.py 产品演示 --section transitions
python scripts/find.py 分层视差 --details
python scripts/find.py 卡片 高亮
python scripts/pptx.py check assets/parallax.pptx --moves "3:!!近松" "3:!!雪山"
```

最后一条命令会读出第 2 → 3 页两个对象的水平位移，分别为 −780 和 −66 像素。想给已排好起止状态的页面写入平滑，可按[操作说明](references/motion.md#morph)生成新文件，或先用[两页练习稿](assets/focus.pptx)熟悉对象配对。

维护时运行 `python -m unittest discover -s tests`，检查索引、文档链接、检索和 PPTX 读写。

</details>

## 能力与来源

- **制作与播放**　技能提供设计流程、技法库、可编辑样稿和辅助脚本。生成 PPTX、导出视频与实际试播取决于 Agent 可用的工具。检查脚本能核对对象的位置和尺寸，实际遮挡、节奏与兼容性仍需放映确认。
- **方法整理**　分类、操作说明、验收条件和演示样稿由本项目整理制作。学习笔记源自 RonniePPT《PPT设计灵感》，[方法库](references/methods.md)保留原记录与补充建议，方便核对具体做法。
