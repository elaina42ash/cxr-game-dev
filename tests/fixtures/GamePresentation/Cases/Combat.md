# 施放与命中

阅读 README、CueChannels、PresentationFacts 和 CombatPresentation。单次动作可以落空，也可能动画先结束、命中随后确认；OnHitConfirmed 由调用方在真实命中后调用。出手音表达施放，Impact 与 hit-confirmed 表达真实命中；每次合法命中分别表达，保留连续命中规则，不加冷却或去抖。

目标是施放、等待结果和命中/结束的阶段清楚。多人或多目标的真实绑定未提供，不推定已经有位置/附着点、伤害计算或多单位调度。固定镜头可保留；当前请求仅讨论演出，不修改战斗规则。
