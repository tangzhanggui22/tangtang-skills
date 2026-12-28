# JIZURA Lyric Video（本地适配，糖糖 2026-12-21）

歌词动态排版（lyric motion）的方法层：把一句歌词拆成 cut，用「部件组合 + 种子」生成可复现的排版动画。与 `lyric_visualizer`（节拍图/母题/代码绘制）互补：那边管音乐结构与绘制，这边管每句歌词的排版部件与变体管理。字幕纪律仍归 `caption_craft`。

## 来源与取舍

- 源：github.com/852wa/JIZURA，**MIT**（Copyright 2026 hakoniwa），v0.14.0；内含 mp4-muxer（MIT），字体走 Google Fonts（OFL，未打包）。只学机制，未装原程序、未复制其代码（原仓 66MB：4MB 单页 HTML、5.5MB AE 脚本、CEP zip）。
- 原版优点：纯静态页、歌词/歌曲不离浏览器、无账号无遥测无 AI 集成；部件库极大（v0.12 起 1,715 个：布局364/入场251/停留102/退场221/装饰260/文字处理122/背景130/运镜71/特效138/转场56），含中文简繁歌词字体替换。
- 不装原因：整包太重且需浏览器交互导出；AE 面板需付费 After Effects；Google Fonts 是唯一联网例外（离线用本地字体替代）。需要成品时可直接用其在线页（免费、本地处理），不必入库。

## 学到的机制（已适配）

1. **部件组合而非模板**：每 cut = 布局×入场×停留×退场×装饰×文字处理×背景×运镜×转场。换种子=换一整套编排；「只换一个部件」微调；锁定喜欢的部件再重掷其余。
2. **Unified look**：同一句歌词复现（副歌）用同一呈现；方向交替；以 `!` 结尾的句子做大命中（闪+震）。随机但不散。
3. **Keep centre free（对 Nana 最值钱）**：歌词拆两半放侧带（宽屏左右/竖屏上下），中间留给人物——歌词层叠在 Nana 演唱画面上不挡脸。导出透明层时分 front（歌词）/back（背景装饰）两层。
4. **对时三件套**：LRC/SRT 导入带时间戳；节拍检测吸附 cut 边界；Tap-to-sync 播放中按键打点（可 0.5×/0.75×+倒数）。歌词提前 0.2s 显示（typesetting）。
5. **歌词语法**：一行一句；`/` 手动切分；`*词*` 强调；`!` 命中；`[interlude 8]` 间奏只留背景；`歌词|注释` 小字注；`#` 注释行。
6. **变体史**：Previous/Next 在变体间走、单行重掷可撤销——随机探索不丢好结果，种子即存档。

## Nana 用法

- 歌曲长视频：Nana 居中演唱 + centre-free 歌词侧带；副歌复现同排版；间奏只留背景装饰。
- 先用脚本把 LRC 转成 cut 计划 JSON（种子固定、可复现），再进 HTML/Canvas 或 ffmpeg 绘制（lyric_visualizer 路径）。

## 脚本

`scripts/lrc_cuts.py`（纯标准库，无网络）：解析 LRC/纯文本歌词 → cut 计划 JSON。种子确定性分配部件、复现句同风格、centre-free 标记、提前 0.2s、interlude/强调/命中语法。

```bash
python3 scripts/lrc_cuts.py song.lrc --seed 7 --centre-free > cuts.json
python3 scripts/lrc_cuts.py --self-test
```
