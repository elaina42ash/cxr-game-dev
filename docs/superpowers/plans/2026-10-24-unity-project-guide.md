# Unity Project Guide Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 交付并安装正式的 Unity 项目运行导览 Skill，保留已有工程导师。

**Architecture:** 主说明承载导览流程，两个按需参考分别承载取证和讲解细节；沿用当前插件发现与校验机制。可复现静态样例随包，行为输出、运行日志和配置备份放在包外，本机工具状态保留本地。

**Tech Stack:** Markdown、简单 YAML、JSON、Python 标准库、现有 Codex CLI、Git。

**Spec:** `docs/superpowers/specs/2026-10-24-unity-project-guide-design.md`。

## Global Constraints

- 仅 Unity；先完整简明概览，再按用户问题深入；默认只读、聊天讲解。
- 插件版本 `1.1.0`，来源 `cxr-personal`，插件标识 `cxr-game-dev@cxr-personal`。
- 既有 `game-engineering-mentor` 四文件字节不变；其他插件、Codex 模型/MCP/权限设置保留。
- 不运行 Unity、dotnet、MSBuild、引擎测试或构建；行为样例仅作静态分析。
- 原有 `.serena` 不删除、不上传；包外记录保留测试与安装证据。

## Review Focus

- 有多个入口或编辑器直接启动时，不把其中一条当作全部运行路径。
- 文档与代码冲突、仅有包名或无静态调用时，不编造当前实际用途。
- 场景/Prefab 缺失或动态创建时，清楚说明证据边界而非假定绑定成功。
- 追问沿已建立的主线深入，避免重新输出整篇环境清单或生成交接文件。
- 本地状态与正常交付文件不同；排除缓存不能掩盖真实漏文件/哈希差异。

## Task 1: 建立行为样例与校验器回归

**Files:** Create `tests/test_validate_bundle.py`; modify `validate_bundle.py` and `.gitignore`。

**Interfaces:** 消费包根、两份清单和两个已交付 Skill；对外保持 `python validate_bundle.py [--root PATH] [--print-checksums]`。

- [x] 在包外创建只读样例、源文件哈希和不加载新 Skill 的对照输出。
- [x] 写测试：两技能有效、缺新 Skill、缺新显示配置/参考、原始资源缺失、本地 Serena、未列入文件、字节漂移。
- [x] 运行 `python -m unittest discover -s tests -v`，观察新增契约失败。
- [x] 明确已交付资源集合，排除 `.serena`，保留其他完整性失败行为；再次运行全套测试。

## Task 2: 编写完整 Skill 与参考

**Files:** Create `plugins/cxr-game-dev/skills/unity-project-guide/{SKILL.md,agents/openai.yaml,references/unity-evidence.md,references/explaining-runtime.md}`。

**Interfaces:** 用户请求 Unity 项目整体运行理解；输出有证据的全局概览和聚焦追问解释。

- [x] 按已确认设计和对照观察写完整内容；引擎事实以对应版本官方资料为核对入口。
- [x] 运行系统 Skill 格式校验、包结构与元数据检查。
- [x] 独立只读样例复跑，检查事实、覆盖、启动差异、追问与前后字节一致。
- [x] 独立整体审阅，修正有证据的重要问题，记录其余决定。

## Task 3: 集成、安装与发布

**Files:** Modify both plugin manifests, `README.md`, `CODEX_HANDOFF.md`, `VALIDATION.md`, `checksums.sha256`; update this plan's completion markers。

**Interfaces:** 输出可校验的 `1.1.0` 包；稳定源和个人安装缓存加载两个技能。

- [x] 同步版本/显示文案，说明真实验证范围与维护方法。
- [x] 确认旧 Skill 字节不变后生成清单，运行全套 Python 测试和完整包检查。
- [x] 提交候选；稳定源快进同步，备份后定向更新此插件。
- [x] 新宿主列出两个 Skill，新 CLI 会话以实际名称调用新 Skill 并保持样例只读。
- 发布后外部验收：核实新标签及 GitHub 重新克隆；包外报告包含调用方式和验证限制。该步执行状态记录在包外，冻结后的本计划不回写发布状态。
