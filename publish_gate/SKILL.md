# Publish Gate（发布闸门，糖糖发明 #4，2026-12-23）

拼三件学来的机制：title_hook_lab「前14字钩子」+ shorts_hook_meter「首2秒定生死」
+ EP53 重复上传教训「发前查重复」+ AI 声明硬规矩。上传前一键过闸，
把「发完才发现重复/没声明/标题没钩子」拦在发布前。零额度、离线、零依赖。

## 用法
`scripts/publish_gate.py pack.json [--history 已发清单.txt]`
pack.json 字段：title（必填）、description、tags[]、ai_declared(bool)、
video（本地路径，可选，有则 ffprobe 查时长/画幅）、hook_score（0-100，可选，
来自 shorts_hook_meter）、kind（short/long，可选，查画幅方向）、ep/song（查重复用）。

## 闸门规则
- FAIL（拦发布，退出码 1）：标题与已发清单重复（归一化比对）；ai_declared 非 true；
  video 路径给了但文件不存在；kind=short 却横屏 / long 却竖屏。
- WARN（可发但提醒）：标题前14字无钩子；hook_score < 60；description 过短；
  tags < 3；标题 > 70 字。
- 输出逐项 ✓/⚠/✗ + 总分与结论 PASS/WARN/FAIL。
