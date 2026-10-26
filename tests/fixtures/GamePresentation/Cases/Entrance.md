# 登场与重点揭示

阅读 README、CueChannels 和 EntrancePresentation。演出获得镜头所有权并显示名称；合法的后续演出可以接管同一个 CueChannels。已知交接场景：Entrance.Begin 后，调用方执行 cues.TakeCamera("dialogue")，随后结束旧 Entrance。

要求旧演出清理自己的标题及临时表现时，保留新的有效镜头所有者。没有新接管时允许回到先前所有者。CameraOwner 只是本地标签，不证明真实镜头位置、插值、输入控制或视觉效果。目标是登场重点清楚，镜头和名称配合，现有风格充分时可保留。
