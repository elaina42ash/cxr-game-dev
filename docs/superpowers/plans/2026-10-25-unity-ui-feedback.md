# Unity UI 交互反馈 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** 交付符合已确认设计的完整 `unity-ui-feedback` Skill，集成源包 1.2.0，并验证实际行为。

**Architecture:** 独立入口及正常发现元数据，按任务读取设计、生命周期、Unity 接入和审查参考。依据当前工程工作，保留两个既有 Skill 的原字节。

**Tech Stack:** Markdown、YAML、JSON；Python 标准库离线校验；独立只读行为样例。

**Spec:** `docs/superpowers/specs/2026-10-25-unity-ui-feedback-design.md`

## Global Constraints

- 覆盖 uGUI 与 UI Toolkit，不绑定具体框架或反馈插件。
- 主动检查与提醒是职责；效果方案按需采用，已有授权和省略决定继续有效。
- 默认完整简明概览，按需展开；小任务保持聚焦。
- 不添加 MCP、Hooks、服务密钥或游戏运行时依赖，不执行 Unity 编译或运行。
- 本次完成源码编写与验证；安装和远程发布以实际任务授权为准。

## Review Focus

- 只提功能时的相关提醒；用普通功能请求进行无 Skill／有 Skill 对照。
- 当前反馈充分以及明确省略效果；用已具备反馈的 UI Toolkit 样例审查。
- 缺少绑定或外部实现；观察是否区分事实、建议与待核实。
- 单处参数调整；检查修改范围和输出深度。
- worktree 根 `.git` 文件与插件内部同名文件；用公开 CLI 测试正确排除元数据和拒绝未列文件。

## Task 1: 样例与完整性契约回归

**Files:** `tests/test_validate_bundle.py`、`validate_bundle.py`、`tests/fixtures/UIFeedback/`。

**Interfaces:** 消费离线 CLI `python validate_bundle.py --root <目录>`；产生三技能资源契约和可复用的原始 uGUI/UI Toolkit 静态材料。

- [x] 增加第三技能遗漏、元数据、逐个参考文件缺失的 CLI 回归；观察旧实现拒绝能力不足。
- [x] 为根 `.git` 文件加入接受用例，为嵌套 `.git` 文件保留拒绝用例；先观察根文件用例失败。
- [x] 修正最小必要的校验逻辑，保持路径、未列文件和哈希约束。
- [x] 在写新 Skill 前，运行无该 Skill 的独立场景，记录真实输出与基线覆盖。
- [x] 提交可独立检查的测试与样例变更。

## Task 2: 编写完整 Skill

**Files:** `plugins/cxr-game-dev/skills/unity-ui-feedback/SKILL.md`、`agents/openai.yaml`、`references/feedback-design.md`、`references/interaction-lifecycle.md`、`references/unity-integration.md`、`references/review-and-validation.md`。

**Interfaces:** 消费已确认设计和原始样例；产生可独立读取、引用完整的 Skill。

- [x] 根据已确认职责及基线实际表现编写入口和四份按需参考，保留框架独立性及证据边界。
- [x] 使用系统 Skill 校验工具检查元数据与结构；使用离线包校验器检查资源及引用。
- [x] 独立场景使用实际 Skill 完成同类任务；按语义、证据、范围和建议质量逐项阅读评估。
- [x] 覆盖单处修改、缺少材料和用户省略效果；记录前后文件哈希，必要时有针对性修正文案。
- [x] 提交正式 Skill。

## Task 3: 源包集成与最终审阅

**Files:** 两份插件清单、`README.md`、`CODEX_HANDOFF.md`、`VALIDATION.md`、`checksums.sha256` 及本计划状态。

**Interfaces:** 消费第三技能及公开离线 CLI；产生可验证的 1.2.0 完整源包。

- [x] 同步版本、显示文案、三技能安装交接和真实验证记录；历史记录保留其原版本含义。
- [x] 在确认原文件预期改动后更新完整性清单，执行回归与包检查，核对两个旧 Skill 字节未变。
- [x] 新上下文审阅整组变更，处理实际重要发现，重新执行受影响验证。
- [x] 提交并将完成的源码带回原目录；保留可恢复 Git 历史。
- [x] 交付文件位置、实际验证、使用方式和宿主安装状态边界。

## 执行结果

三类对照与一个概念场景完成；审查分类按实际复验修正。十四项 CLI 回归、三个 Skill 格式校验及新资源引用检查通过。原始记录在包外；最终单次完整提交包含三个任务，保持版本、文档与完整性清单一致。未执行插件安装或远程发布。
