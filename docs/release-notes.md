# v3.1.0 · 研究记录、图表与修订 / Evidence, plots and revisions

[本地工具](tools.md)新增实验记录交接、五类图的导出检查、图库预览和改稿差异定位。个人配置与模板放在安装目录外。

[Offline tools](tools.en.md) now cover study handoff, export checks for five plot types, reference previews and revision flags. Keep private preferences and assets outside the installation.

# v3.0.0 · 统一研究与写作流程 / Integrated workflow

整合本地 2.x 工具与公开版双语指南。新增研究设计、科研图表、体裁编辑、可复算示例及 Office 检查。个人配置留在本机。

Combines local 2.x utilities and the public bilingual guides. Adds research design, figure planning, editing, reproducible examples and Office checks. Personal settings remain local.

# v1.0.0 发布说明 / Release notes

这是从本地学术写作技能整理出的首次独立公开版本。

- 中文首页、中文优先入口和界面提示；提供英文 README、入口说明及 11 组双语参考。
- 将院校模板改为用户选择的运行时输入，公开包不附带模板二进制、校徽或原研究材料。
- 移除依赖私人模板段落序号、固定幻灯片与内部运行库的转换器。
- 重写属性清理工具：新副本输出、拒绝覆盖、保留正常图表与备注、同步移除自定义属性登记。
- 按任务规模审查，明确未完成的渲染、域刷新和独立审查；不强制每个任务双审或禁止所有临时渲染格式。
- 增加本地结构检查、合成正常/失败测试、行为评估规范与跨平台 CI。
- 根据首轮 Windows CI 的实际失败，修复非中文代码页下的中文日志输出，并加入回归测试。
- 采用 MIT 许可证；第三方资产不在授权范围。

This first standalone public edition adds Chinese-first discovery and documentation, English guides and 11 paired references; makes institutional templates user-supplied; excludes private source-specific converters and internal runtimes; rewrites property cleaning to create new copies while preserving charts/notes and removing custom-property registrations consistently; scales review to the task and discloses unavailable validation; adds structural checks, synthetic success/failure tests, behavioral evaluation specifications and cross-platform CI; and uses MIT without licensing third-party assets.

The initial Windows CI failure exposed non-Chinese output-code-page handling; UTF-8 CLI output and regression tests fix that issue.

行为评估规范本身不代表已经执行独立智能体审查。本次发布不包含真实论文产物的逐页视觉验收。

Behavioral specifications are not evidence of an executed independent-agent review. This release does not include every-page visual acceptance of a real manuscript artifact.
