# Quota Sprint（额度恢复抢拍器，糖糖发明 #6，2026-12-25）

拼法：money_deadline_radar 截止排序 + publish_gate 就绪过闸 + 长视频分段续拍的段数预算。
额度一恢复不用临场想：先拍哪条、拍几段、哪条被挤掉、替补顶谁，一次算清。零额度、免费。

## 用法
`python3 scripts/sprint.py jobs.json --quota <今天可用段数> [--today YYYY-MM-DD]`
jobs 每条：name / deadline / segments / value(0-100) / ready / fallback_for(可选)。
紧迫分 = value/(剩天数+1)；没就绪不占额度；额度不够整条就先拍部分段存续拍点；过期直接点名放弃/替补。

## 实测（2026-12-25 圣诞三条，quota=4）
维也纳（截止12-26）先拍3段 → 科尔马替斯特拉斯堡先拍1段存续拍点 → 布拉格排后 →
斯特拉斯堡已过期点名 → EP179没就绪不占额度。今天唯一动作：维也纳第1段。
样例数据 ~/workspace/goals/goal-3/hidden_files/christmas-jobs.json。
