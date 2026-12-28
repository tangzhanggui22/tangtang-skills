# Daily Invent + Make（每日发明 + 收录待做）

用户 2026-12-21 定版：「最好是每天都发明创造」「这些收录的以后要做」。

## 每天两件，不许只存不做
1. **做掉收录队首 1 件**：跑 `scripts/make_queue.py` 刷新 `~/workspace/your_files/收录待做队列.md`，取队首真正做掉——审仓/装适配技能/实测/改进/出成品，结论回写分享链接收集表对应行。
2. **发明 1 个新东西**：把学来的机制拼起来自己造——新工具、新技能或新玩法，必须有成品（能跑的脚本/能看的样片/能用的页面），不许只写想法。优先零视频额度、免费、贴赚钱线（Nana/歌曲/游戏/白嫖/提示词）。

## 边界（不变）
- free-only；成人/无许可证/克隆真人/绕验证/多账号薅额度不做；主账号不用危险白嫖。
- Nana 每日 3 Shorts + 4 长优先，发明不挤 Nana 额度。
- 新技能同步大脑复刻包；完成即更新链接表 + 队列。
- 报用户只报结论：今天做了哪件收录、发明了什么、成品在哪。一两句中文。

## 发明日志
- 2026-12-21 #1 本技能 + make_queue.py：链接表 408 行自动排成待做队列（293 件），未来 7 天一天一件。
- 2026-12-21 #2 shorts_hook_meter 首2秒钩子检测器：量音频/动作/亮度/切镜打0-100分，合成对照9/51/100校准，成品 ~/workspace/custom-skills/shorts_hook_meter/scripts/hook_score.py + 样片 ~/workspace/your_files/daily-invent-2026-12-21/。同日收录队首@GeekCatX 6赛道已做：cctv_hud_overlay技能+样片。
- 2026-12-22 #3 title_hook_lab 标题钩子实验室：前14字钩子+EP43城市/造型槽+方针排序，12条候选打分，圣诞样例最高90分，成品 ~/workspace/custom-skills/title_hook_lab/scripts/title_lab.py + ~/workspace/goals/goal-3/files/标题实验室-圣诞样例.md。同日收录队首@yamada_ai_tech自动收集帖已做：link_card_triage收录滑卡技能（661行→30张卡）+ ~/workspace/goals/goal-3/files/收录滑卡.html，队列510→508（修make_queue已做件出队）。
- 2026-12-23 #4 publish_gate 发布闸门：标题前14字钩子+首2秒分+查重复+AI声明+画幅一键过闸，好包100分PASS/坏包（EP53式重复+没声明）0分FAIL实测，成品 ~/workspace/custom-skills/publish_gate/scripts/publish_gate.py + ~/workspace/goals/goal-3/files/发布闸门-样例.md。同日收录队首@liu1385839 8仓清单帖已做：tianlaiyinge/cinematic-video-master（MIT）适配装 cinematic_video_master+prompt_pack.py（斯特拉斯堡样例），dichenxiang/muse-video-prompt无许可证只学机制，队列509→508，大脑包75技能。
- 2026-12-24 #5 money_deadline_radar 赚钱截止雷达：9个真实截止日按危险分排序+今天唯一动作（上传授权今晚续），成品 ~/workspace/custom-skills/money_deadline_radar/scripts/radar.py + 数据 ~/workspace/goals/goal-3/hidden_files/deadlines.json。同日收录队首@slashui 180天出海手册已做：源仓186星无许可证只学机制，适配装 validate_first_gate+gate_check.py三例实测（博客/白嫖站结论联盟号先别申），队列508→507，大脑包77技能。
- 2026-12-25 #6 quota_sprint 额度恢复抢拍器：截止排序+就绪过闸+段数预算，圣诞三条 quota=4 实测（维也纳先拍、科尔马替斯特拉斯堡存续拍点、过期点名），成品 ~/workspace/custom-skills/quota_sprint/scripts/sprint.py + 数据 ~/workspace/goals/goal-3/hidden_files/christmas-jobs.json。同日收录队首@kkkm2238 Muse周边6仓已做：muse-doctor机制适配装 workspace_doctor 原创体检（大脑包233文件error0/warn144，埋雷样例全抓），LearnMuse重叠只学verifier，长视频无许可证只学续拍机制，两个编辑器插件跳过，热舞早已装；队列507→506，大脑包79技能。注：源仓克隆未过执行风险检查，未运行/复制其代码。
- 2026-12-26 #7 first5s_recut 首5秒重剪：自动找最强Drop从爆发前0.3秒重剪，合成死开头样片Drop定位5.0秒准、首2秒-37→-6.3dB、钩子分29→73，成品 ~/workspace/custom-skills/first5s_recut/scripts/recut.py + 样片 ~/workspace/goals/goal-3/hidden_files/daily-2026-12-26/。同日收录队首@Yarad_ai 12仓AI视频工作室清单已做：12仓逐仓审（生成5仓要独显只学机制、HunyuanVideo自定义许可证慎用、Video2X AGPL不抄码、Theatre.js停更跳过），超分插帧机制原创适配装 video_polish_line（320x240@15→640x480@30实测），队列506→505，大脑包81技能。
- 2026-12-27 #8 jam48_kit 48小时游戏Jam脚手架：一键生成540x960竖屏可玩骨架（触摸/键盘/分数/命/重开，零外部资源）+交赛清单+itch元数据，Slapjam #4（12-29开赛12-31交）直接用，样例verify PASS/node --check过/塞CDN坏样例FAIL点名，成品 ~/workspace/custom-skills/jam48_kit/scripts/scaffold.py + 样例 ~/workspace/goals/goal-3/hidden_files/daily-2026-12-27/slapjam-sample/。同日收录队首@okapi_fukugyo 18免费仓帖已做：18仓逐仓核（5已装/3已审只学/2单独排队/6跳过），impeccable（Apache-2.0）去AI味检测机制原创适配装 anti_slop_gate（堆味页0分FAIL/干净页100分PASS），队列504→503，大脑包83技能。
