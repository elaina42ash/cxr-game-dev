# Unity 测试设计与执行实施计划

> 执行：Native。使用 superpowers:executing-plans；主代理实施全部产品与真实业务任务，独立测试上下文只消费冻结案例，最后一次独立完整分支审阅。

**Goal:** 交付完整 unity-testing，帮助 Unity 程序员自主委托业务分析、实际测试与专业学习。
**Architecture:** 独立 Skill，主说明、显示配置及七份按需参考；沿用源码/精简发布合同和现有 MCP。
**Tech Stack:** Markdown、YAML、Python 标准库；Unity 实操依宿主现有能力与项目授权。
**Spec:** ../specs/2026-11-03-unity-testing-design.md

## Global Constraints

- 版本1.10.0，标识 unity-testing，显示“Unity 测试设计与执行”；自然语言测试请求可发现，加载后按任务选择启用与档位。
- 保留既有12项82文件与133份夹具的集合和字节，保留来源、图标与完整性排除规则。新文件UTF-8 LF。
- QA和Native台账放包外；仅合成原始案例进入新Testing夹具。真实账号/密钥/业务快照不入插件或Git。
- 本轮不安装、不推送Main、不打标签、不发布Release；真实业务缺陷只报告。

## Review Focus

- 技术测试全绿但业务未跑时，标准/深入不得整体宣称通过。
- 已有任务授权复用与数据影响扩大分开；测试预设选择不扩大仅启动授权。
- MCP存在不证明可以操作界面；API、界面事件和设备输入的证据层级准确。
- 探索补测以当前业务和授权为界，未知规则不制造已确认缺陷。
- 恢复与最终清理分开；报告先交付，清理审批受限不绕过。

## Task 1: Skill及行为验证

**Interfaces:** 消费冻结原文件与原始案例；产出九文件资源集合、实际回答和评估，供Task2实测与Task3登记。

- [x] 核对Main、分支codex/unity-testing；冻结82/133原集合；原47方法与源码校验通过。
- [x] 保存Spec/Plan/台账，冻结五组合成任务，至少五个独立无说明上下文。
- [x] 主代理编写SKILL.md、agents/openai.yaml和七份参考：business-and-scenarios.md、test-design-and-depth.md、business-execution.md、environment-and-data.md、automation-and-evidence.md、results-and-cleanup.md、theory-and-teaching.md。
- [x] 新说明下运行五组对应独立样本与连续选择协议样本，阅读回答并依据实际差异修订和复验。
- [x] 校验显示配置、UTF-8 LF、本地引用与资源集合；记录任务提交和命令退出码。

## Task 2: Pregnancy真实业务验收

**Interfaces:** 使用Task1说明及其规则；产出真实UI/持久化/恢复证据或准确阻塞状态，不改变正式业务代码。

- [x] 只读确认实际项目/实例/规则与现有MCP，梳理日记真实入口、业务规则、关联影响及测试账号状态。
- [x] 准备必要驱动的具体代码，集中确认身份、创建/修改范围、关联影响、恢复及必要的内存编译；授权前继续独立检查。
- [x] 实际跑打开→输入保存→列表详情→关闭重开→修改再保存→持久化关联核对及范围内探索。首次详情失败，记录为功能验收未通过，不以其余通过掩盖。
- [x] 实际查看截图，保存原始证据和结果，恢复编辑器与约定状态；材料保留，清理在最终结果交付后待用户选择。

## Task 3: 资源合同、发布与独立审阅

**Interfaces:** 消费九文件集合与Task1/2证据；产出13项91文件源码、精简包和最终结果。

- [x] 四类CLI回归先RED：整项遗漏、逐件遗漏、缺件构建、重算安装包哈希后的遗漏。再增量登记9文件，51个测试方法全GREEN。
- [x] 双清单升1.10.0，更新源码/安装README、交接、验证与checksums，旧82/133不变。
- [x] 完整unittest、validate_bundle、包外构建/解压/validate_release全通过；核对源码/安装插件逐字节一致，QA/测试不入包。
- [x] 候选提交后一次最强可用模型完整分支审阅；一项重要的记录一致性问题已修正，人工证据核对RED→GREEN、51方法完整回归通过；无轻微遗留。
- [x] 修正后的干净源码导出与独立校验通过，归档哈希已记录；交付源码/安装包/记录/示例，材料保留待用户清理选择。
