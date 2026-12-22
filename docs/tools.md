# 本地工具

[English](tools.en.md)

以下元数据清理命令使用 Python 3.10+ 标准库。其他工具及可选依赖见下方。

```sh
python scripts/scrub_ooxml_metadata.py local-inputs/source.docx outputs/clean.docx
python scripts/scrub_ooxml_metadata.py local-inputs/source.pptx outputs/clean.pptx --title "学术答辩"
```

先自行创建输出文件夹。输入输出扩展名必须相同，输出文件必须不存在；源文件不会被覆盖。成功退出码为 0，失败为非零。

工具清除标准核心属性中的标题、主题、说明、作者、最后修改者、关键词、分类、内容状态、标识符、修订号和时间，支持显式设置新标题；清除扩展属性中的公司、经理、超链接基址和模板字段；移除自定义属性以及对应的包关系和内容类型登记；归一化 ZIP 时间并移除 ZIP 额外字段和注释。其余部件的解压后字节保持不变。

**这不是完整脱敏器。** 正文、批注、修订、讲稿备注、图片、预览缩略图、自定义 XML、嵌入数据和外部链接仍然保留。不要把返回的成功状态当成“可以公开发布”。日志仅列出变更部件名，不打印被清理的属性值；无网络访问或自动下载。

支持常规未加密、未签名的 `.docx`/`.pptx` ZIP 包；输入文件及总解压大小上限均为 128 MiB，部件数上限 10,000。拒绝重复部件名、越界路径、数字签名包和缺少必要入口的文件。不支持宏文件、加密 Office 文件或完整 OOXML 合规认证。未知扩展属性不会被保证清理。

清理后可在原稿与副本中核对版式、引用和正文。所有科学、隐私和视觉判断仍由真实检查完成。

## 从原始记录到交付

从技能根目录运行。两个独立的模拟实验分别演示数值绑定与配对分析。前三条只需 Python 3.10+ 标准库。

```sh
python scripts/research_check.py profile examples/research/pairs.csv --group condition --pair subject
python scripts/research_check.py verify examples/research/check.json
python scripts/figure_gallery.py examples/research/gallery.json paired poster dense
python scripts/paired_plot.py examples/research/pairs.csv new-plot --pair subject --group condition --value score --before A --after B --ylabel "Score (points)"
```

- profile 统计行数、缺失、重复、数值范围和配对完整性。空串、NA、N/A、null、NaN 按缺失处理。分组只返回组大小，仍需避免公开敏感汇总。
- 复制[核验清单](../examples/research/check.json)，所用文件均放在清单目录或其下。where 使用字符串精确匹配唯一一行。可减 baseline，times100 将比例转为百分数或将比例差转为百分点，最后按 places 四舍五入。示例应得到 2.4。pattern 只含一个 {}，含上下文，在指定部分的单段中恰好命中一次。part 可填 text（Markdown、TXT、TeX 单行）、body（Word 主文档段落）、slide1 或 notes1（PPT 包内 XML 编号，需核实显示顺序）。不展开宏、不识别图内数字。另查相反说法、旧数字和隐藏文字。退出码 0 表示所列项通过，1 表示不匹配，2 表示输入错误。
- figures 按给定设计宽度、放置宽度与最小字号计算缩放结果。位图填 required_ppi，并指定清单目录下的 png 相对路径或像素宽 pixels。指定 png 时读文件头尺寸，记录摘要，拒绝像素宽冲突。未指定文件时只检查计算参数。
- [图库](../examples/research/gallery.json)存参考来源、权限和设计要点。先限定图型，再按匹配标签数排序，like 加一，reject 排除，select 仅置顶本次任务。反馈以任务、图型、全局为优先顺序，neutral 可解除继承。默认只读，写入方式见下文。
- paired_plot 需 Matplotlib 3.7+。两组各一条观测才绘图，重复端点标次数。新目录包含 PDF、SVG、PNG 和配对均差摘要，样例为 4 对、均差 2 分。其他图型见[选型指南](../references/zh/scientific-figures.md)。

```sh
python scripts/ooxml_audit.py templates/opening-defense.pptx
python scripts/compare_ooxml.py before.docx after.docx
python scripts/set_word_equation_font.py source.docx new.docx
python scripts/render_equations.py equations.json new-equations
powershell -File scripts/render_office.ps1 -InputFile deck.pptx -OutputDirectory new-preview
```

前两项检查结构、隐私线索和内容层差异。公式字体设置需 lxml，渲染需 Matplotlib 和可用字体，输入示例 `{"equations":[{"id":"eq1","tex":"x^2"}]}`。Office 预览需 Windows 和桌面 Office，只打开可信副本。查看每页 PNG，检查公式、折行、遮挡及页边。

## 研究记录、改稿和实绘

从技能根目录运行。将示例复制到项目工作区再改动。before.md 和 after.md 由用户提供，输出路径使用新目录或新文件。

```sh
python scripts/study_plan.py examples/research/study.json
python scripts/revision_check.py before.md after.md
python scripts/data_plot.py strip examples/research/pairs.csv groups --x condition --y score
python scripts/research_check.py verify groups/qa.json
python scripts/figure_gallery.py examples/research/gallery.json paired poster --html cards.html --bundle choices.json
```

### 实验与返修

以[模拟研究](../examples/research/study.json)为起点。每个 run 写明配置和同单位整数成本，done 绑定 output 和 sha256_lf，失败记录 reason，在跑任务预留成本。指纹是文本 CRLF 换成 LF 后的 SHA-256。输入可加 input 和 input_sha256_lf。按清单顺序评估下一项，实际启动前另查进程、授权和截止时间。可选 screening 记录检出 retrieved、重复 duplicates、初筛排除 screened_out、未获取 unavailable、各理由排除 excluded、纳入篇数 included_reports 与研究数 studies。

把 claims 的 runs、destinations、limit 和 check 连到章节、证据范围和核数清单。若核数项与运行产物不对应或证据失效，暂停使用相关结论。退出 0 代表记录自洽，仍可能有计划和历史失败。1 表示证据冲突，2 表示输入错误。示例的消融尚未执行，结果只能归于方案组合。

revision_check 比较同类文本稿（TXT、MD、TeX）、两份 DOCX 或两份 PPTX。输出段号与数字、常见单位、引文、方向、否定和限定语差异。退出 1 需复读，2 为输入错误。0 只说明未检出标记变化。检查主语互换、因果、图内文字和引文支撑仍需阅读原稿。差异报告可能包含敏感数字。

### 绘图与图库

- 数据概览同时给出中位数、混合类型提示。至少四个有效数值才按含端点四分位数统计 1.5 倍四分位距外的记录，保留原始行。
- data_plot 需 Matplotlib 3.7+。scatter 画数值关系，line 按唯一横坐标升序画单个序列，strip 显示分组原始点和中位数，ecdf 只指定 --x。示例 strip 不展示同一对象的配对关系，比较个体变化优先 paired_plot。可传 --xlabel、--ylabel 和本机可用的 --font。其余图型按指南另作设计。
- 两个绘图入口都检查画布边界、相邻刻度标签和缺字。导出的 qa.json 默认按 85 mm、8 pt 和 300 ppi 核验。先改为实际 width_mm、required_pt、required_ppi 再运行 verify。示例 check.json 的 F1 是独立尺寸算例。最终目检重合点、注释遮挡和缩放后的文字。
- 图库可用 --query 和 --limit 过滤预览。给条目添加 image 相对路径后，Pillow 可生成本地 PNG/JPEG 缩略图；未提供图片时展示说明卡。--bundle 导出本任务同图型所有选中项的元数据。复制清单到工作区后加 --set task B select --save next.json，在原清单同目录另存。作用域为 task、kind、global，clear 清除该层设置。未授权时不记录长期偏好。
