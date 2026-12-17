<div align="center">

简体中文　·　[English](README.en.md)

# PPT 设计灵感

**让 AI Agent 用画面的变化，讲清一个问题。**

从 287 条设计笔记里主动选技法，把构图、裁切与 PowerPoint 平滑动效做进可编辑的幻灯片。

[下载 Skill](https://github.com/liixnglinb/ppt-design-inspiration-skill/archive/refs/heads/main.zip)　 · 　[下载演示 PPTX](https://github.com/liixnglinb/ppt-design-inspiration-skill/raw/refs/heads/main/assets/parallax.pptx)　 · 　[浏览技法库](references/逐条索引.md)　 · 　[查看技能规则](SKILL.md)

<a href="references/creative.md"><img src=".github/preview/parallax.gif" width="740" alt="圆形观测窗打开，松树从月亮前掠过，远处的雪山只移动了一小段，月亮留在原位"></a>

**《月亮为什么跟着我走？》**　·　8 页可编辑样稿　·　PowerPoint 实际放映节选

</div>

## 先盯住月亮，再看树梢

同一段路，近处的松树从眼前掠过，远处的月亮却像跟着人走。这套演示先让观众亲眼看到差异，再把刚才的风景拆开，解释为什么会这样。

| 第 4 页 · 把风景拆开 | 第 6 页 · 换个角度看 |
| :--- | :--- |
| ![月亮、雪峰与松树分层显示，并标出各自的画面位移](.github/preview/layers.png) | ![俯视图中观察点 A 和 B 保持不变，两条视线在远处相交](.github/preview/angle.png) |
| 在宽 1280 像素的模拟画面中，松树移了 780 像素，雪峰只移了 66 像素。 | 保持脚步之间的距离不变，让目标逐渐远离。两条视线的夹角随之变小。 |

这段演示组合了第 **251** 集的圆窗揭幕、第 **158** 集的分层视差、第 **8** 集的拆分和第 **97** 集的多状态平滑。[查看分镜、对象名与时间参数 →](references/creative.md)

## 快速开始

**先看效果**　用支持平滑切换的 PowerPoint 打开[八页样稿](assets/parallax.pptx)，从头放映。想看它怎么做，打开「选择窗格」，对照第 2、3 页的 `!!近松` 和 `!!月亮`。

**安装到 Codex**　在终端运行以下命令，适用于首次安装。已安装的用户请先检查本地改动。

```sh
git clone https://github.com/liixnglinb/ppt-design-inspiration-skill.git "$HOME/.codex/skills/ppt-design-inspiration"
```

也可以[下载 ZIP](https://github.com/liixnglinb/ppt-design-inspiration-skill/archive/refs/heads/main.zip)，把解压后含有 `SKILL.md` 的文件夹改名为 `ppt-design-inspiration`，放进 Agent 的技能目录。重启 Codex，在新对话里试试下面的请求。

> 用 $ppt-design-inspiration 给学校摄影社做 4 页可编辑的 PPT，讲清楚裁切怎样改变一张照片的故事。只用我上传的这张站台照，先让大家猜，再揭晓全景。请附放映预览。

你只需提供材料、听众和交付要求。即使没有指定集号，技能也要求 Agent 查阅原笔记和对应做法，先做最关键的一段，再检查成品。例如这张站台照可以固定人物，让画框先露出送别的人，再露出进站的车。观众会发现，自己对同一个表情有了两种解读。

## 按你想讲的内容找技法

| 想让观众看懂什么 | 可以怎么做 | 从这里开始 |
| --- | --- | --- |
| 改造前后，哪里变了？ | 对齐同一处地标，滑动裁切边界，在原位置比较两张照片 | [第 11、28 集 · 前后对照](references/layout.md#compare) |
| 这件产品如何装起来？ | 固定机身，沿装配方向拆出零件，再依次归位 | [第 8、97 集 · 对象配对](references/motion.md#morph) |
| 一组作品中，哪件值得细看？ | 把选中的缩略图扩成满版，再回到原来的位置 | [第 20、26 集 · 焦点轮换](references/layout.md#focus) |
| 怎样从全景里找到一个细节？ | 锁定同一处坐标，用局部放大镜呈现纹理 | [第 55 集 · 图片裁切](references/image.md#crop) |
| 一段历程的转折在哪里？ | 保留完整时间轴，推近关键节点，再回到全局 | [第 1 集 · 时间轴](references/structure.md#timeline) |
| 几组数据之间能直接比较吗？ | 让所有小图共用轴范围、刻度与类别顺序 | [第 219 集 · 比较尺度](references/data.md#scale) |

只交 PDF、限制页数或必须保留模板时，技能会按限制选择静态对照、构图或页内动画。[看看同一份图书馆数据如何做成简报、通知和现场演示。](references/briefs.md)

<details>
<summary><strong>再试两条提示词</strong>　产品演示与研究答辩</summary>

### 产品演示

> 用 $ppt-design-inspiration 和附件中的零件图做一个 5 页产品演示。让观众看清三个部件怎样配合，装配方向以图纸为准。保留可编辑的编号和标注，手动翻页。

### 研究答辩

> 用 $ppt-design-inspiration 把实验结果整理成一页静态答辩图。三组数据共用尺度，保留单位和样本量。请同时交付可编辑的 PPTX 和 PDF。

</details>

<details>
<summary><strong>本地工具</strong>　检索笔记、写入平滑、检查主体位移</summary>

在仓库根目录使用 Python 3.9 或更高版本运行。脚本只依赖标准库。可以一次查询多个集号，多个文字关键词则须同时命中。

```sh
python scripts/find.py 8 97 158 251
python scripts/find.py 卡片 高亮
python scripts/pptx.py check assets/parallax.pptx --moves "3:!!近松" "3:!!雪山"
```

最后一条命令会读出第 2 → 3 页两个对象的水平位移，分别为 −780 和 −66 像素。想给已排好起止状态的页面写入平滑，可按[操作说明](references/motion.md#morph)生成新文件，或先用[两页练习稿](assets/focus.pptx)熟悉对象配对。

维护时运行 `python -m unittest discover -s tests`，检查索引、文档链接、检索和 PPTX 读写。

</details>

## 能力与来源

- **制作与播放**　技能提供设计流程、技法库、可编辑样稿和辅助脚本。生成 PPTX、导出视频与实际试播取决于 Agent 可用的工具。检查脚本能核对对象的位置和尺寸，实际遮挡、节奏与兼容性仍需放映确认。
- **资料来源**　仓库原始笔记整理自 RonniePPT《PPT设计灵感》，覆盖 287 个集号。前 30 条记录较详细，其余多为题名。[完整索引](references/逐条索引.md)将原笔记和本项目补充的应用建议分栏呈现。示例与参数为本项目制作，未逐集复核原视频。
