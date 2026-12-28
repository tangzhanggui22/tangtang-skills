# Validate First Gate（先验证闸门，2026-12-24 收录做掉）

来源：@slashui 一人公司180天出海手册帖 + huifer/affiliate-to-cross-border-ecommerce
（2026-12-24 实查 186 星、43 fork、无许可证文件——只学机制，不复制其文本/代码，
本技能规则为糖糖按咱们情况自写）。帖子与评论区已读（22,243 浏览、519 收藏）。

## 学到的机制（一句话）
顺序就是钱：先用内容+联盟营销验证有没有生意，验证成立才碰供应链/囤货；
评论区真坑：Amazon Associates 申请后 180 天内须出满 3 笔合格订单否则关号，
新站等自然流量熬不过窗口——流量起来再申号。

## 咱们的用法
任何新赚钱线（博客/白嫖站联盟、游戏上架、歌曲分发、新频道）开跑前和每周复盘时
过一遍闸门，只回答一个问题：现在该继续验证、进下一阶段、还是停掉。
用户无库存不卖货（「我没有卖货」），所以「供应链阶段」在咱们这 = 投入真金白银/
签约/囤任何东西之前的那道门，默认永远先验证。

## 用法
`scripts/gate_check.py venture.json`
字段（都可选，缺了按 0/未做算）：name、days_running、content_pieces、
monthly_clicks、inquiries、orders、conversion_rate、profit_per_order、
affiliate_applied_days_ago（null=还没申）、affiliate_orders_in_window、
spend_so_far（已投入金额，>0 且没验证过会报警）。

## 闸门规则（自写阈值，可调）
- 阶段判定：orders>=3 或 inquiries>=10 → 已验证，可进下一阶段；
  content>=10 且 clicks>0 → 验证中，继续做内容别投钱；
  days>=90 且 clicks==0 且 orders==0 → 停掉或换题，别熬。
- 联盟号窗口：还没申且 monthly_clicks<100 → 先别申（窗口会过期）；
  已申：算 180 天还剩几天、还差几单，剩<30 天且差单 → 红色预警。
- 花钱报警：orders==0 且 spend_so_far>0 → 未验证先花钱，违反轻资产顺序。
- 输出逐项 ✓/⚠/✗ + 结论 ADVANCE / KEEP_VALIDATING / STOP / DONT_APPLY_YET。
