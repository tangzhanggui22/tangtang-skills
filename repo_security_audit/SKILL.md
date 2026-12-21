---
name: repo_security_audit
description: 整仓安全审计流程：许可证、危险模式、凭据/外发面、供应链，机器可读结论。审第三方仓/fork 前用。
---

# 整仓安全审计（本地适配，糖糖 2026-12-21）

机制参考 cloudflare/security-audit-skill（MIT，官方，fork 候选）多阶段审计；与 skillspector_audit（预筛打分）、defect_audit（缺陷）分工：本技能管整仓裁决。

## 阶段
1. 身份：仓库真实存在、license 文件原文、stars/最近推送/维护状态。无 license=只学机制不 fork 不复制。
2. 危险模式 grep：curl|bash、eval/exec 远程代码、webhook/外发 URL、读 cookie/浏览器登录态/凭据、删文件、改系统配置、自动更新拉新代码。
3. 账号面：是否要 API key/付费/绑卡/多账号/绕限流反检测；主账号永不挂代理拦截类工具（如 caveman 本地代理只学短答原则）。
4. 内容面：成人训练、真人换脸无授权门、克隆他人声音、版权搬运、卖账号引流——命中跳过或只学机制。
5. 重复面：与 ~/workspace/custom-skills/ 已装对照，重复标重复不重装。
6. 裁决四档：fork+适配 / 只学机制 / 跳过 / 重复，每仓一句话理由进链接表。fork 前确认许可证允许；上游代码不盲跑，适配写原创版并实测自有脚本。
