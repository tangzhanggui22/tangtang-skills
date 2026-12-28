# Jam48 Kit（48小时游戏Jam脚手架）

发明 #8（2026-12-27）：game_dev_studio 的可玩优先 + publish_gate 的发前过闸 +
money_deadline_radar 的截止日清单，拼成一键开赛工具。Slapjam #4
2026-12-29 开赛、12-31 交（竖屏、$500奖池）正好用。

## 用法
```
python3 scripts/scaffold.py new <dir> --title "名" --theme "主题" --deadline 2026-12-31
python3 scripts/scaffold.py verify <dir>
```
生成：index.html + game.js（540x960竖屏、触摸/鼠标/方向键、分数/命/结束/重开
全通的接拍子骨架，零外部资源，itch.io离线embed不崩）+ CHECKLIST.md
（主题揭晓后改名、首5秒可玩、音效、难度爬坡、zip根目录、封面截图、截止前交）
+ itch.json（embed尺寸/方向元数据）。主题出来只换美术与规则，不重搭循环。

## 实测（2026-12-27）
- 生成 slapjam-sample：verify PASS（3200字节），node --check game.js 通过。
- 塞入CDN外链的坏样例：verify FAIL 并点名 external resource。
- 脚手架页过 anti_slop_gate：100/100。
样例在 ~/workspace/goals/goal-3/hidden_files/daily-2026-12-27/slapjam-sample/。

## 边界
骨架是起点不是成品：交赛前必须按主题换玩法/美术/音效，清单逐项打勾。
不挤 Nana 视频额度，纯本地免费。
