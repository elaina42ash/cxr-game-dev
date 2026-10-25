# 工程与导览收紧 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 完成两项已确认收紧，交付 1.3.0，更新个人安装并推送既有 GitHub main。

**Architecture:** 在现有两个 Skill 的入口及参考中精确补充触发、任务选择和协作规则，保留完整工程判断和主线导览能力。现有 UI Skill 六文件保持原字节。

**Tech Stack:** Markdown、YAML、JSON；Python 标准库校验；独立对话行为检查；本机官方 Codex CLI 和 Git。

**Spec:** `../specs/2026-10-25-game-engineering-mentor-refinement-design.md`、`../specs/2026-10-25-unity-project-guide-refinement-design.md`。

## Global Constraints

- 工程 Skill 仅支持 Unity，普通任务主动提议工程方式；开关按当前功能记住，显式要求直接进入。
- 自动读取说明不代表用户选择开启；关闭后保留正常开发与必要正确性检查。
- 导览保持只读、首次完整简明、后续沿问题深入；普通开发中的完整导览需要实际价值及用户选择。
- 两者独立启用、复用已有认识，保留 UI Skill 的独立行为和内容。
- 不运行 Unity、编译、构建或改变其他插件配置；只定向安装本插件，正常快进推送，不强制推送。

## Review Focus

- 自动选用与用户点名区分：普通用户消息测试询问，另测显式请求直接进入。
- 同任务多轮沿用、新独立目标重置、用户切换及关闭后正确性：连续对话验证。
- 导览提议不能变成实施前置条件：局部任务及工程关闭场景验证。
- 既有主要系统、数据资源与未知边界：复用 HarborGame 和 PartialGame 的只读材料。
- 安装发现与真实调用分别核实；配置字节、UI Skill 和其他插件清单前后比较。

## Task 1: 修改与行为验证

**Files:** 两个既有 Skill 的入口、显示配置及各两份参考。

**Interfaces:** 保留 `game-engineering-mentor` 与 `unity-project-guide` 标识和目录，不改变宿主隐式选择默认值。

- [x] 冻结旧版副本，观察普通功能与导览基线，记录真实差异。
- [x] 精确修改工程任务开关、Unity 范围、证据分类和两项协作规则；保留有效内容。
- [x] 新上下文验证未选择、开启、关闭、同任务、新任务、显式调用和导览追问；只读材料前后哈希一致。
- [x] 校验元数据、引用，并确认 UI Skill 原字节。

## Task 2: 集成、安装与推送

**Files:** 两份插件清单、README、CODEX_HANDOFF、VALIDATION、完整性清单及本计划。

**Interfaces:** 保持 `cxr-game-dev@cxr-personal`、已注册稳定源及三个 Skill 身份。

- [x] 更新源包 1.3.0 与真实验证说明，执行十四项离线回归及完整性检查。
- [ ] 独立审阅并修正实际重要问题，提交后将结果正常快进至原源码目录。
- [ ] 比较稳定源并快进更新，备份配置和旧缓存，使用本机支持的官方命令更新插件。
- [ ] 新宿主发现三项 1.3.0 Skill，新 CLI 实际调用；核对配置、其他插件及缓存内容。
- [ ] 推送并核对 GitHub main 提交，保存包外安装验证记录；交付结果和调用方式。

发布后的安装、调用与远端结果记录于包外个人安装记录；不为补写上述执行状态而改变已发布包的字节和校验清单。

实施补充：真实 CLI 在普通“下一步”请求中暴露了方法选择边界，目标发布版本补进至 1.3.1。修正范围、对照与复验见 `VALIDATION.md`，最终安装和推送结果仍记录于包外。
