# 机关联动与恢复

阅读 README、CueChannels、PresentationFacts 和 WorldPresentation。世界所有者可调用 BeginUnlock，随后在真实解锁完成时调用 CompleteUnlock 并通知视图。局部视图可以在等待期间隐藏或退出，世界业务仍继续；世界所有者显式取消时允许 CancelUnlock。

已解锁状态重新进入时同步灯状态，不重播新解锁结果。探索与解谜留白保留，不默认持续高亮或强制镜头。门模型、远处对象绑定、声音与延迟调度尚未提供；目标是因果关系和当前结果清楚，不把本地灯或请求记录当真实门已播放。
