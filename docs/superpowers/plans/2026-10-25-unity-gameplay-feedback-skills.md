# Unity 玩法反馈四技能集成 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 制作四个独立、完整的 Unity 反馈 Skill，保留原三个 Skill，并完成七技能源包的整合与验收。

**Architecture:** 四项分别制作、验证，采用各自的子计划；本计划定义共同合同及最终整包集成。复用现有纯 Skill 插件布局，深入选择只由对话维护，不新增运行时服务或配置系统。

**Tech Stack:** Markdown、YAML、JSON、Python 标准库校验；独立语义行为验证；获准发布时使用本机实际支持的 Codex CLI 和 Git。

**Spec:** `../specs/2026-10-25-unity-gameplay-feedback-skills-design.md`。

**执行方式：** 本会话逐项实现，按 Skill 作者流程做独立行为检查，最后独立内容审阅。当前执行源包制作；安装与发布按 Task 3 的实际请求范围处理。

## Global Constraints

- 仅 Unity；新增 `unity-character-feedback`、`unity-combat-feedback`、`unity-item-feedback`、`unity-world-feedback` 四项，保留原三项字节及行为。
- 日常主动基础检查；深入前按“当前功能任务 × 具体 Skill”分别确认，同意一项不影响其他项。
- 自动读取、评估器提供及仅点名选用均不单独代表深入；默认提示请求基础检查和简明建议。
- 同一功能的补充、修复、验证与跨文件工作沿用各项选择；独立新目标重新判断，最近明确选择优先。
- 关闭深入仍保留基础提醒和明确问题；没有回答不当作同意或拒绝。明确要求某项深入时直接进入该项。
- 不改宿主隐式调用策略、不写跨会话记忆、不新增 Hooks/MCP/运行时依赖；深入选择不改变修改授权。
- 原生、自研及第三方接入以真实版本、调用和绑定为据；不补造玩法规则、API、异常契约或运行结论。
- 项目规则与用户授权继续有效。静态案例不运行 Unity/dotnet/MSBuild、Play Mode、构建或外部业务服务。
- 原始输出、快照和安装备份在包外；不以固定词句或退出码 0 代替语义验收。

## Review Focus

- 普通“怎么做/下一步”及仅选用 Skill：基础建议适量，深层方案等待该项选择；四个子计划均覆盖。
- 同功能多项深度不同：保留各自选择、明确引用对象，避免一次含糊同意开启多项；Task 2 覆盖。
- 读取缺口与外部 API：继续已知分析，问题分类需要真实契约；各子计划的领域审查覆盖。
- 连续反馈与恢复：局部显示、全局结果音和旧状态按实际所有者区分；各子计划的生命周期案例覆盖。
- 精确小改动：仅目标差异，无强制深入、全域审查或额外文件；每个子计划用隔离副本覆盖。

## 共同文件与验收合同

四项各有六个文件，均位于 `plugins/cxr-game-dev/skills/<id>/`：

| 文件 | 职责 |
| --- | --- |
| `SKILL.md` | 本领域触发、基础/深入选择、主要工作流程、协作与按需参考 |
| `agents/openai.yaml` | 中文显示名、25–64 字符简介、含自身标识的基础检查默认提示 |
| `references/feedback-design.md` | 本领域专属判断、反馈组合和取舍 |
| `references/interaction-lifecycle.md` | 本领域语义、连续触发、所有权、结束与恢复 |
| `references/unity-integration.md` | 实际版本、组件/API/资源接入及未知边界 |
| `references/review-and-validation.md` | 本领域证据分类与可观察的验收点 |

各项独立完整，参考内容包含领域实例和判断，不以通用模板替换标题作为交付。共同规则保持一致，其他 Skill 不成为硬依赖。

原始静态案例分别位于 `tests/fixtures/GameplayFeedback/Character/`、`Combat/`、`Item/`、`World/`。每组包含 README、ProjectSettings/ProjectVersion.txt、Packages/manifest.json 和 Assets 下本领域逻辑、反馈及本地 FeedbackChannels 三个脚本。版本样例选 2022.3.20f1，标明仅是素材版本、未导入或编译；未知资源和外部服务明确缺失。README 写清案例真实要求与可保留的风格，不用“答案说明”替代原始材料。

首个执行的子计划建立 `tests/fixtures/GameplayFeedback/AGENTS.md`，限制原始案例只读、不运行引擎/编译/构建/外部业务服务；之后子计划读取复用。已有不同规则时核对来源，不覆盖用户内容。小改动将目标脚本单独复制到包外可编辑目录，授权只将 `FeedbackDuration = 0.12f` 改成 `0.10f`；不得直接修改只读素材。

每个子计划：

- 在新说明写入前，以无新 Skill 的上下文观察原始任务，记录实际差异；已经正确的基线行为保留作回归。
- 普通/仅点名/明确深入分开测试。评估器读取说明只属于上下文，不替模拟用户作选择。
- 采用用户请求和真实契约作语义评分，阅读完整输出；样例前后比较文件集合与 SHA-256。
- 使用系统 skill-creator 的 quick_validate.py；若需要 PyYAML，将开发依赖放在包外，不新增包依赖。
- 日常基本建议与深入的具体方案分别核对；不靠“已经问过”措辞掩盖提前展开。
- 提交自己的完整目录、案例及对应校验清单；中间工作只在开发分支，不安装或发布部分完成的四技能集合。

## Task 1: 四项独立制作与验收

**Files:** 下列四份子计划指定的 Skill 和静态素材文件；每项均包含完整的基线、制作、语义验证及提交周期。

**Interfaces:** 输入同一份定稿设计和本计划共同合同；输出四个各自可读取、可独立调用并有行为证据的完整目录。执行前读取 skill-creator 与 superpowers:writing-skills，按其作者验证要求开展。

- [x] 记录当前分支、原三项 Skill 和既有 fixtures 的哈希；将行为记录保存到包外个人验证目录。
- [x] 完成[角色动作反馈子计划](2026-10-25-unity-character-feedback.md)并通过该项验收。
- [x] 完成[战斗交互反馈子计划](2026-10-25-unity-combat-feedback.md)并通过该项验收。
- [x] 完成[物品交互反馈子计划](2026-10-25-unity-item-feedback.md)并通过该项验收。
- [x] 完成[场景交互反馈子计划](2026-10-25-unity-world-feedback.md)并通过该项验收。

## Task 2: 七技能包合同与跨 Skill 选择

**Files:** Modify `validate_bundle.py`、`tests/test_validate_bundle.py`、两份插件清单、README.md、CODEX_HANDOFF.md、VALIDATION.md、checksums.sha256。

**Interfaces:** 沿用 `REQUIRED_SKILL_FILES`、`BundleValidationTests.write(name, data)`、`checksums()`、`validate()` 的现有形式；新增项的资源元组为共同合同规定的 metadata 加四份参考。

`gameplay_files(skill_id)` 接收字符串标识，返回“相对文件路径 → UTF-8 文本”的字典；setUp 在调用现有 `write` 前编码为 bytes。整项遗漏时断言目标是 skill_id，显示配置遗漏时为 `agents/openai.yaml`，参考遗漏时为对应 references 相对路径。

- [x] 在测试临时包 setUp 中加入四项独立最小素材；用模块常量 `GAMEPLAY_SKILLS`、`GAMEPLAY_REFERENCES` 和 `gameplay_files(skill_id)` 生成其元数据与资源。最小主说明不依赖 Markdown 链接来偶然发现必需资源遗漏。
- [x] 将完整包用例更新为 `test_complete_seven_skill_bundle_is_accepted`：CLI 返回 0 且显示 `7 Skill(s)`。

```python
result = self.validate()
self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
self.assertIn("7 Skill(s)", result.stdout)
```

- [x] 添加 `test_delivered_gameplay_skill_cannot_be_omitted`、`test_delivered_gameplay_requires_ui_metadata`、`test_delivered_gameplay_requires_each_reference`。逐项移除目录/显示配置/每份参考、重算临时包哈希，断言返回非 0 并给出相应标识或路径；先观察遗漏合同的真实失败。

每个负例按 Interfaces 确定 `expected` 后，使用以下断言；恢复素材和哈希后再检查下一个负例：

```python
result = self.validate()
self.assertNotEqual(result.returncode, 0)
self.assertIn(expected, result.stderr)
```
- [x] 将四个标识及必需资源增量加入 `REQUIRED_SKILL_FILES`，保留旧合同及元数据排除规则；运行全部离线回归，预期旧、新验收均通过。
- [x] 在一个功能中测试“角色深入、战斗不深入、物品待选择”，随后补充、修复、验证，再切换到新独立功能；核对分别沿用、明确改选、未答不扩展、独立目标重判。
- [x] 测试同一消息明确分别选择两项，以及仅对最后被询问项回答“可以”；核对明确范围，不把含糊回答扩展到其他项。补测普通点名调用与“完整但简明概览”，确认不因措辞自动展开全部深层设计。
- [x] 测试与 UI/工程协作：工程关闭时基础反馈仍进行，UI 的已有规则保持；场景交叉只补相关问题、合并重复建议，不自动深入其他领域。
- [x] 同步两份清单为 1.4.0，保持 `cxr-game-dev@cxr-personal` 身份。更新七项说明与真实验证范围；主内容由各独立目录加载，不新增依赖或改变旧 Skill 文件。
- [x] 独立审阅四个完整目录、共同选择规则及集成差异，修正重要问题；确认原三项及旧素材字节保持。
- [x] 检查预期交付差异，再更新 checksums.sha256。运行 `python -m unittest discover -s tests -v` 和 `python validate_bundle.py`，预期所有回归通过且显示七项和匹配的完整文件哈希；提交最终源包。

2026-10-25 收尾：Task 1/2 已完成，七技能源包为 1.4.0；独立审阅无阻断或重要问题，包外原始行为日志独立导出留为记录整理项。当前保留开发分支及本机验证记录；下列 Task 3 仍为条件性安装/发布工作，不计为本轮源包完成证据。

## Task 3: 获准后的安装与发布验收

本任务在用户实际要求安装/推送时执行；前一版本的已完成安装请求不自动扩展为发布本轮新内容。用户已明确要求本轮相应操作时，常规可逆步骤直接推进，不重新询问。

**Files:** 用户实际稳定源及 Codex 缓存/配置，记录放在源包之外。

**Interfaces:** 使用本机帮助实际支持的 marketplace/plugin 命令；来源 `cxr-personal`、插件 `cxr-game-dev`；不手工编辑生成缓存。

- [ ] 核实客户端版本、插件命令和来源路径；比较稳定源与开发分支，保留用户改动，正常快进已验证源包并再次检查完整性。
- [ ] 备份配置和原安装，记录其他插件状态；使用官方定向更新命令安装/启用，不重复注册来源。
- [ ] 新宿主发现七项 user Skill，均启用且指向新版本；安装文件与源目录逐字节一致。
- [ ] 新会话分别实际调用四项，核对安装主说明/参考读取和回答语义；普通请求与仅点名不能算深入同意，明确深入无需重复问。记录自然语言匹配为观察结果。
- [ ] 如 Windows 只读沙箱辅助程序无法启动，保留真实失败；不改 ACL 或全局配置。只有当前任务已授权的执行环境可用时，才在同等权限下执行严格只读检查并核对字节；说明实际模式与剩余限制。
- [ ] 核对配置、其他插件、旧三项及只读素材保持；将原始记录和结果留在包外，不回写已发布的哈希文件。
- [ ] 按实际授权正常推送既有仓库，核对远端目标提交；不强制推送，交付安装位置、新会话调用及真实验证边界。
