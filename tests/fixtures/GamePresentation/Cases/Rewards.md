# 奖励与结算展示

阅读 README、CueChannels、PresentationFacts 和 RewardsPresentation。OnRewardAccepted 每次收到一条已经确认的奖励回执，记录成功次数并更新最新局部标签；ConfirmedRewards 是回执次数，不是物品数量。每次确认可请求结果音，不锁定连续回执，最新标签覆盖符合现有要求。

结果音由独立全局所有者管理，局部视图隐藏/回收只结束自有显示，已确认的结果音按全局规则收尾。普通补给保持短促，重要奖励可以有重点，但真实品质、数量、去向和重要性来自业务，当前未提供。没有样式、动画、音频实现或绑定，LocalFlash 字段不证明已闪光。
