# 学术写作 · Academic Writing

**中文** | [English](README.en.md)

面向开题报告、学位论文和答辩演示的中文优先 AI 技能。帮助智能体把研究问题、来源证据、作者修改和文档版式连起来，并支持英文与中英双语交付。

它是一套可移植的写作规范和本地辅助工具，不是自动完成论文的服务，也不附带模型、账号或云端接口。

## 可以做什么

- **起草与重写**：先检查研究主线与证据，再组织章节和打磨语言。
- **带批注 Word 修订**：保留作者人工修改，追踪批注对定义、正文、图表和结论的影响。
- **答辩 PPT**：从研究问题和证据组织讲述顺序，检查可编辑图表、引文和投影可读性。
- **文献与公式**：区分题录核验和全文通读，核对引文支撑、符号、单位和编号。
- **双语核验**：检查术语、数字、否定、因果和结论强度，避免翻译放大结果。
- **交付检查**：记录实际检查范围；没有渲染或审阅时如实标记草稿状态。

## 安装

先克隆到一个新的目录：

```sh
git clone https://github.com/Gusuhanfeng/academic-writing.git
```

将整个仓库文件夹以 `academic-writing` 为目录名放入客户端的技能目录；至少保留 `SKILL.md`、`SKILL.en.md`、`references/`、`scripts/`、`docs/` 和 `agents/`。已有同名技能时先备份，并比较后再更新，避免混合旧资源。

| 客户端 | 常用个人目录 | 常用项目目录 |
| --- | --- | --- |
| Codex | `~/.agents/skills/academic-writing/` | `.agents/skills/academic-writing/` |
| Claude Code | `~/.claude/skills/academic-writing/` | `.claude/skills/academic-writing/` |

目录发现规则以当前客户端为准，参见 [Codex 官方技能说明](https://learn.chatgpt.com/docs/build-skills)和 [Claude Code 官方技能说明](https://code.claude.com/docs/en/skills)。无法自动发现时，可直接要求智能体完整读取本仓库的 `SKILL.md`，再按其中的相对路径读取参考。安装不会自动替换当前会话已经加载的技能；建议在新任务中验证。

## 使用示例

```text
使用 $academic-writing，只读审查这份开题报告：检查论证主线、证据缺口、引文与公式，先不要修改文件。
```

```text
使用 $academic-writing，修订这份带批注 Word。以作者最新修改稿为准，保留带批注原稿，生成新的清洁版本及简短修改说明。
```

```text
使用 $academic-writing，把已核实的研究材料组织成 12 分钟中文答辩 PPT。缺失结果保留为计划，不补造数据；保留现有讲稿备注。
```

```text
使用 $academic-writing，核对中英文摘要是否语义等价，重点检查因果关系、数字、术语和结论强度。
```

在 Claude Code 中可使用 `/academic-writing`，或直接在提示中指定技能名称。纯规范无需额外 Python 包。附带的属性清理工具与验证测试需要 Python 3.10+；Word/PPT 生成和渲染能力由所在环境提供，本仓库没有捆绑渲染器。

## 结构与维护

- [SKILL.md](SKILL.md)：中文优先入口和任务路由。
- [SKILL.en.md](SKILL.en.md)：英文入口说明。
- `references/zh/` 与 `references/`：11 组中英文专题规范。
- [工具说明](docs/tools.md)：安全生成属性清理副本；不宣称完整匿名。
- [评估场景](docs/evaluation.md)：6 个用于人工或独立智能体验证的行为场景。
- [贡献指南](CONTRIBUTING.md)：双语维护、测试与隐私约定。

```sh
python scripts/validate_skill.py .
python -m unittest discover -s tests -v
```

自动检查覆盖结构、内部文件链接、中英文参考配对、可疑发布内容和辅助工具的正常/失败行为。它不验证论文的科学正确性，也不等同于 Word/PPT 全页视觉验收。

## 模板与发布边界

院校模板由使用者提供，HIT 配置是按需参考，不代表院校认可或最新规定。公开包不包含原 Word/PPT、校徽、论文全文、私人材料及内部运行库，也不包含依赖固定段落位置或指定私人幻灯片的旧模板转换器。

默认中文沟通；英文交付依用户要求，中文优先不改变原稿的权威语言。仓库发布范围和源自本地版本的差异见 [发布说明](docs/release-notes.md)。

采用 [MIT 许可证](LICENSE)，第三方资产边界见 [NOTICE.md](NOTICE.md)。
