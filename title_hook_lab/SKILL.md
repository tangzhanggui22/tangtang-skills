# Title Hook Lab（标题钩子实验室）

糖糖发明 #3（2026-12-22）。拼三件学来的机制，零视频额度、离线：
- shorts_hook_meter「首2秒定生死」→ 标题前14字必须有钩子词（30分权重最高）；
- EP43 公式（热门城市 + 新造型首秀 + 最强 Drop 0-2s）→ 城市/造型/Nana 槽位分；
- yamada 滑卡「方针只排序不淘汰」→ 一次生成12条打分排序，人只挑。

## 用法
```
python3 ~/workspace/custom-skills/title_hook_lab/scripts/title_lab.py \
  --city Strasbourg --outfit "red velvet dress" --song "Christmas Drop"
python3 ~/workspace/custom-skills/title_hook_lab/scripts/title_lab.py --check "旧标题" "新标题"
```
打分：钩子位置30 + 城市20 + 造型15 + Nana名10 + 长度15 + 数字/疑问各5，
太长/全大写扣分。≥70 可直接用，<70 换钩子或补槽位。发 Nana Shorts 前
和 shorts_hook_meter 一起过：一个管画面首2秒，一个管标题首14字。
样例输出：~/workspace/goals/goal-3/files/标题实验室-圣诞样例.md
