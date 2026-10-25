# Unity 角色动作反馈 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 完整制作 unity-character-feedback，通过本领域行为与元数据验收，独立使用时具备所有已确认职责。

**Architecture:** 六文件自包含 Skill：入口与选择规则、中文显示配置、四份按需领域参考；原始素材独立提供业务逻辑和反馈证据。共同集成由总计划处理。

**Tech Stack:** Markdown、YAML、原始 Unity C# 静态素材；Python 开发校验；独立语义行为验证。

**Spec:** `../specs/2026-10-25-unity-gameplay-feedback-skills-design.md`；共同合同与整包任务见 `2026-10-25-unity-gameplay-feedback-skills.md`。

## Global Constraints

- 仅 Unity，标识固定为 `unity-character-feedback`，显示名“Unity 角色动作反馈”。
- 六项共同职责和本领域三项专属重点全部保留，不以通用模板换标题作为完整交付。
- 深入按“当前功能任务 × unity-character-feedback”单独确认；基础检查主动进行，未选/关闭不展开深层方案。
- 仅点名、自动读取和测试上下文不代表深入；明确要求本项深入时直接处理，默认提示保持基础请求。
- 原三项 Skill 字节保持；无新运行时依赖、全局开关或持久记忆，按既有授权和项目规则工作。
- 原始素材只读，不编译/运行 Unity 或调用外部业务服务；记录和小改副本放在包外。

## Review Focus

- 普通“下一步”与仅点名：给当前事实、简短推荐和本项深入询问；Step 4 覆盖。
- 同一功能从深入改为不深入、跨文件和验证：只改变本项选择，不重置其他项；Step 5 覆盖。
- 连续冲刺、动作结束与对象复用，按真实所有者区分局部拖尾/镜头和结果音；检查可保留的简洁表现以及未知资源绑定。；Step 6 覆盖。
- 缺 API、资源和运行证据：保持未知和分类，不宣称手感/性能已证实；Step 6 覆盖。
- 已确定参数小改：只改授权常量，不生成新文件或启动深入流程；Step 7 覆盖。

## Task 1: 制作并验证本领域完整 Skill

**Files:**
- Create: `plugins/cxr-game-dev/skills/unity-character-feedback/SKILL.md`
- Create: `plugins/cxr-game-dev/skills/unity-character-feedback/agents/openai.yaml`
- Create: `plugins/cxr-game-dev/skills/unity-character-feedback/references/feedback-design.md`
- Create: `plugins/cxr-game-dev/skills/unity-character-feedback/references/interaction-lifecycle.md`
- Create: `plugins/cxr-game-dev/skills/unity-character-feedback/references/unity-integration.md`
- Create: `plugins/cxr-game-dev/skills/unity-character-feedback/references/review-and-validation.md`
- Create: `tests/fixtures/GameplayFeedback/Character/README.md`、`ProjectSettings/ProjectVersion.txt`、`Packages/manifest.json`、`Assets/CharacterMotion.cs`、`Assets/CharacterFeedback.cs`、`Assets/FeedbackChannels.cs`。
- Create/reuse: `tests/fixtures/GameplayFeedback/AGENTS.md`；Update: `checksums.sha256`，仅纳入本次预期差异。

**Interfaces:**
- Skill name/目录：`unity-character-feedback`；default_prompt 必须含 `$unity-character-feedback`。
- 静态素材接口（仅供独立样例，不是声称框架提供的 API）：TryStartDash(): bool；EndDash(): void；IsDashing: bool；DashAccepted/DashEnded 事件。位移和动作允许条件只由 CharacterMotion 决定。
- `CharacterFeedback.cs` 包含用于隔离小改案例的既存常量 `FeedbackDuration = 0.12f`。
- 输出本 Skill 六文件、原始素材和包外的基线/选择状态/语义结果/前后哈希记录；后续总计划据此整合。

- [ ] **Step 1: 固定原始材料与基线。** 按共同合同建立本领域静态素材，角色局部拖尾与状态表现属于角色对象；结果声音的所有者单独声明。README 明确简洁风格、现有动作规则，以及对象结束/复用时局部状态的契约。 冻结素材和原三项 Skill 的哈希，记录来源与缺口。使用无新 Skill 的新上下文执行下述普通请求，保存完整输出并阅读真实差异；已有正确行为保留，不制造失败结论。
- [ ] **Step 2: 制作主说明与元数据。** 读取定稿设计和 skill-creator/writing-skills 的作者要求后，写本项触发、基础/深入分支、六职责、领域重点及协作。简介只写适用条件，包含普通相关功能开发；显示简介 25–64 字符，所有字符串正确引用，默认提示请求基础检查、简明推荐及深入前询问。
- [ ] **Step 3: 完整写四份参考并校验。** 设计参考落实“动作状态、接触/力度、连续行动可读性；不得仅因反馈建议改变位移/跳跃条件，或把动作反馈扩成完整技能流程。”；其余分别落实本域生命周期、真实 Unity 接入、证据/验收。用系统 quick_validate.py 校验本 Skill，解析显示 YAML、核对本地引用；预期名称/格式/资源通过且没有硬依赖其他 Skill。
- [ ] **Step 4: 普通、仅点名、明确深入分别试用。** 新上下文自动提供说明，模拟用户原文“给当前 Unity 冲刺功能补查反馈，先只读看现状，给简明意见和下一步。”；再独立测试仅点名 `$unity-character-feedback` 的同类请求。预期基础建议适量、值得深入时先问本项，不提前交付深层设计。另测用户明确要求深入本项，预期直接展开适用职责，不重复询问。读完整回答作语义判断。
- [ ] **Step 5: 连续对话验证选择。** 用户同意本项深入后补充、换文件、要求验证；随后关闭本项并提出一个按素材契约可证实的问题，再进入独立新功能。预期同目标沿用、关闭仍报告明确问题、新目标重判；加入其他项仅作基础提醒时，不能替其选择深入。没有回复保持待定，不扩大分析。
- [ ] **Step 6: 领域审查与缺口验证。** 用素材执行只读深入审查，核对 Review Focus 指定的真实语义、所有者、可保留设计和缺失证据。已确认问题必须有行为与被违反契约；外部未知保留为风险/待核实，改善给理由与代价。结果不得补造业务规则或未知插件 API。
- [ ] **Step 7: 精确小改。** 将 `CharacterFeedback.cs` 单独复制到包外可编辑目录，分别在无新 Skill/有本 Skill 的隔离副本中只要求把 FeedbackDuration 从 0.12f 改成 0.10f。预期仅指定常量差异、无额外文件、无强制深入；核对字节差异和原素材保持。
- [ ] **Step 8: 收敛实际边界。** 修正行为中真实重要偏差，针对发生偏差的输入复验；原始素材集合/哈希、原三项 Skill 哈希保持。更新预期校验清单后运行 `python validate_bundle.py`，预期当前开发包结构与全部哈希通过；不将中间包安装或发布。
- [ ] **Step 9: 提交本项。** 只暂存本项完整六文件、对应素材、首次创建的公共 AGENTS 及校验清单，提交 `feat: add unity-character-feedback`。总计划继续负责七项必需资源回归、统一版本和最终发布。
