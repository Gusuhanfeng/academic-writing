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
- figures 按给定设计宽度、放置宽度与最小字号计算缩放结果。位图另填像素宽和目标 ppi。尺寸由使用者或上游提取，未自动测量。
- [图库](../examples/research/gallery.json)存参考来源、权限和设计要点。先限定图型，再按匹配标签数排序，like 加一，reject 排除，select 仅置顶本次任务。反馈以任务、图型、全局为优先顺序，neutral 可解除继承。只读，保存偏好需显式修改本地清单。
- paired_plot 需 Matplotlib 3.7+。两组各一条观测才绘图，重复端点标次数。新目录包含 PDF、SVG、PNG 和配对均差摘要，样例为 4 对、均差 2 分。其他图型见[选型指南](../references/zh/scientific-figures.md)。

```sh
python scripts/ooxml_audit.py templates/opening-defense.pptx
python scripts/compare_ooxml.py before.docx after.docx
python scripts/set_word_equation_font.py source.docx new.docx
python scripts/render_equations.py equations.json new-equations
powershell -File scripts/render_office.ps1 -InputFile deck.pptx -OutputDirectory new-preview
```

前两项检查结构、隐私线索和内容层差异。公式字体设置需 lxml，渲染需 Matplotlib 和可用字体，输入示例 `{"equations":[{"id":"eq1","tex":"x^2"}]}`。Office 预览需 Windows 和桌面 Office，只打开可信副本。查看每页 PNG，检查公式、折行、遮挡及页边。
