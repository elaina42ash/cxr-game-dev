# SettingsDesk

Unity 2022.3 的 uGUI 设置页摘录。目标输入是鼠标和键盘，整体沿用现有简洁风格。

页面提供音效开关和保存按钮。保存接口返回实际结果，当前规则允许连续保存；本次不调整操作权限、不增加遮罩或新控件。项目自己的 `DeskSignals` 用于已经接受的按钮点击通知，`CueSink` 接收音频语义键。

`SettingsAssembly` 表达已有绑定关系；未提供完整场景、Canvas、EventSystem 或实际音频适配实现。只能据此进行静态分析。
