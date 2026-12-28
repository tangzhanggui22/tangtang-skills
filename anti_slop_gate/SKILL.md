# Anti-Slop Gate（去AI味闸门）

2026-12-27 收录做掉：@okapi_fukugyo 18免费仓帖逐仓审后，原创适配 pbakaus/impeccable
（Apache-2.0，131616★，2026-12-27仍在更新）的确定性检测机制。不跑上游
`npx impeccable install`（自动安装不照做），规则与代码全原创。

## 用法
```
python3 scripts/slop_check.py page.html [more.html] [--json]
```
发网页/空间/游戏页/白嫖站页面前过一遍：<70 分 FAIL 不发，逐条按 P0→P3 改。
查：紫蓝渐变、Inter独占、卡套卡、胶囊圆角泛滥、奶油底衬线默认、emoji当图标、
毛玻璃、渐变字、全居中、阴影泛滥、占位文案、图没alt、没lang/viewport、
标题跳级、小字号、灰字压彩底。纯本地正则+HTML解析，无LLM无联网无费用。

## 实测（2026-12-27）
- 故意堆满AI味的样页：0/100 FAIL，14条命中（P0占位文案起）。
- 干净样页与 jam48 脚手架页：100/100 PASS。
- 纯Inter页：94分，inter-only 命中。
样例在 ~/workspace/goals/goal-3/hidden_files/daily-2026-12-27/。

## 边界
只查静态HTML/CSS文本，不渲染、不查对比度真值（灰字压彩底是启发式提醒）。
与 frontend_image_direction（定方向）、publish_gate（发视频前）分工：本闸门管页面成品。
