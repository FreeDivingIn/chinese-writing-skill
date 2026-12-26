# Chinese Knowledge Writing v2.5.2

基于中文知识写作项目 v2.0 的模块化重构，参考 [Clarity v0.2.1](https://github.com/addyosmani/clarity/blob/main/SKILL.md) 的按需加载、模式分离和诊断/评估结构。新增研究与阶段控制参考文件。保留七项原则及真实性、作者保真和编辑授权约束。

## 使用

将整个 `chinese-knowledge-writing` 目录放入支持 Agent Skills 的宿主所规定的技能目录。由宿主发现 `SKILL.md`，按相对路径加载参考文件。具体安装路径和脚本执行能力取决于宿主；在仅支持项目指令的环境中，可保留主指令并上传参考文件，确保实际能够读取。不要仅复制主文件而遗漏参考文件。

本包不依赖第三方 Python 库。运行 `python3 scripts/prose_stats.py draft.md` 可获得辅助诊断。运行 `python3 -m unittest discover -s tests` 可检查脚本和路由文件完整性。

## 文件职责

- SKILL.md：事实和权限、表达 Review 与执行分工、正文核心写作原则（含交付前硬检查）和模式路由。
- references/：按需读取的八份参考文件；细化各阶段执行，不另设平台配置。
- scripts/：中文文本诊断，不判定 AI 作者身份。
- evals/：评估协议与人工构造的回归用例。
- `records/`：运行时按需创建的本地目录，用于保存经用户确认的问题、修正差异和原因。目录由 Git 忽略。
- tests/：本地脚本与引用完整性测试。

## 更新与迭代

`SKILL.md` frontmatter 中的 `metadata.version` 是当前版本号。修改规则或内容时同步更新它，并让本文件标题的版本号保持一致。

修改后的检查顺序：

1. 同步改动：规则或路由变更时，一起检查相关 `references/` 与 `evals/`；新增或改名参考文件时，更新 `SKILL.md` 模式表的必读文件、文内链接和 `tests/test_skill.py`。
2. 本地检查：在包根目录运行 `python3 -m unittest discover -s tests`，确认脚本测试、参考文件引用和关键标题通过；有失败先修正再交付。
3. 规则评估：涉及写作规则或评审标准的变化，按 `evals/JUDGE.md` 使用相同模型、输入、资料、工具范围及设置对旧版和新版做盲评对照，记录模型、日期、输入、资料快照、工具限制和完整输出。
4. 回归用例：将新发现的场景补入 `evals/cases.jsonl`，保持 `id` 唯一。用例和评估记录是人工设计的回归材料，不是已验证的基准结果。
5. 发布版本：检查和评估通过后，同步更新 `SKILL.md` 与 README 的版本号，并在本节记录本次变化与受影响文件。

v2.5.2 要求在修正用户明确指出的问题后，主动说明差异和原因，经用户确认后再写入本地记录。

v2.5.1 移除随包分发的 `samples/`，在 `SKILL.md` 中补充本地执行记录约定，并通过 `.gitignore` 忽略 `records/`。

## 来源与变更

本 Skill 以现有中文写作项目的七项原则与研究—Review—输出机制为基础，结合 Addy Osmani 的 Clarity v0.2.1 的工作模式、作者素材获取、编辑保真、文体适配和评估方法重新组织。属于面向中文知识写作的独立整合方案，并非 Clarity 全文翻译。

- [Clarity / SKILL.md](https://github.com/addyosmani/clarity/blob/main/SKILL.md)
- [Clarity / interview.md](https://github.com/addyosmani/clarity/blob/main/references/interview.md)
- [Clarity / longform.md](https://github.com/addyosmani/clarity/blob/main/references/longform.md)
- [Clarity / edit.md](https://github.com/addyosmani/clarity/blob/main/references/edit.md)
- [Clarity / review.md](https://github.com/addyosmani/clarity/blob/main/references/review.md)
- [Clarity / JUDGE.md](https://github.com/addyosmani/clarity/blob/main/evals/JUDGE.md)
- [Good writing, with or without an agent](https://x.com/addyosmani/status/2130198795678015606)（原文由用户提供）

本包独立编写中文规则，未复制 Clarity 的 Python 脚本。未实现其网站、插件命令及自动评测服务。正式写作效果仍需对照评测。
