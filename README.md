# PPT 设计灵感

让 Agent 主动查阅 287 条 PPT 设计笔记，选出适合当前材料的做法，落实到画面并验收。用户无需记住集号。制作可放映的新稿时，默认先设计一段能讲清内容的主体动效。静态交付则使用适合印刷或阅读的构图、图像与数据技法。

**[技能入口](SKILL.md)　[287 条索引](references/逐条索引.md)　[创意分镜拆解](references/creative.md)　[下载八页视差实验](assets/parallax.pptx)**

打开《月亮为什么跟着我走？》，在支持平滑切换的 PowerPoint 中从头放映。第 2 → 3 页先盯住月亮，第 7 → 8 页再盯住树梢。两次移动方向相反，近景总是移动得更远。第 5 → 6 页用固定的两个观察点解释原因。

## 直接使用

将仓库放进 Agent 的技能目录，文件夹名为 `ppt-design-inspiration`，确保下一层直接是 `SKILL.md`。例如新装到 Codex 默认目录，可在已安装 Git 的终端执行以下命令。已安装时保留原目录，先检查是否有本地修改。

```sh
git clone https://github.com/liixnglinb/ppt-design-inspiration-skill.git "$HOME/.codex/skills/ppt-design-inspiration"
```

重新启动 Codex 后，在新对话中试用。

> 用 $ppt-design-inspiration 做一份给摄影社看的四页 PPT。用同一张站台照片，演示裁切怎样改变故事。交付可编辑文件和放映预览。

> 用 $ppt-design-inspiration 把附件改成面向评委的 6 页答辩 PPT，含封面，限时 4 分钟。请用一张可编辑的图讲清核心结果，保留原始数据和局限，最后交付 PPTX。

> 用 $ppt-design-inspiration 只重做第 4 页。参考第 11 集做改造前后对比，照片别拉伸，保留其他页面和备注。

> 用 $ppt-design-inspiration 参考第 175 集，做两页可编辑的焦点切换，让观众先注意周二，再看周三。使用平滑，告诉我哪些效果已经实际验证。

[两页基础练习](assets/focus.pptx)使用虚构的图书馆观测数据，适合测试 `!!focus` 下划线的平滑配对。另见[同一份材料的三种做法](references/briefs.md)。

## 如何选方法

| 任务 | 可查的做法 |
| --- | --- |
| [版式与焦点](references/layout.md) | 封面、双栏、卡片轮换、前后对比 |
| [图片与层次](references/image.md) | 镂空、相交裁图、虚化、聚光、主体出框 |
| [结构与路径](references/structure.md) | 历程、路线、流程分支、因果、关系图 |
| [数量与尺度](references/data.md) | 百分比、面积、漏斗、趋势与表格 |
| [平滑与动画](references/motion.md) | 对象配对、画外预置、旋转中心、节奏与降级 |

技能本身是制作指南。实际生成、渲染和播放演示需要 Agent 环境提供相应工具。下列可选脚本只依赖 Python 3.9+ 标准库，在仓库根目录运行。

```sh
python scripts/find.py 第149集 287
python scripts/find.py 卡片 高亮
python scripts/pptx.py check assets/parallax.pptx --moves "3:!!近松" "3:!!雪山"
```

多个集号一起查，文字关键词须同时命中。已有排好两态的本地 PPTX，可按照[动效说明](references/motion.md#morph)为指定页写入平滑，输出为新文件。检查脚本只能读取文件结构，仍需看导出结果并在目标软件试播。

维护者可运行 `python -m unittest discover -s tests` 检查索引、链接、检索和 PPTX 读写。

## 资料范围

仓库原始资料整理自 RonniePPT《PPT设计灵感》，共 287 个集号。前 30 条含较详细的方法，其余多为简短题名。原始笔记、后补应用建议分栏展示。指南与演示是便于迁移方法的新示例，未逐集复核视频，不包含原视频画面或逐字稿。
