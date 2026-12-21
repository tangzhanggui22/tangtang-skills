---
name: muse_core_backup
description: Muse 核心状态本地备份：dry-run 先行、凭据文件硬排除、秘密扫描、SHA-256 清单、空目录恢复演练。与 handover 互补。
---

# 核心备份（本地适配，糖糖 2026-12-21）

机制学自 ccches/muse-backup-kit（MIT，已审纯标准库零联网）；本技能为原创精简版 scripts/core_backup.py，未复制上游代码。fork 待令牌扩权限。

## 规矩
- 默认 dry-run 只打清单，人确认后 --execute 出本地 zip；工具不联网不上传。
- 凭据类文件名硬排除（.env/*token*/*secret*/*.pem/*.key/id_rsa*/*credential*），清单只记计数不记路径。
- 正文疑似秘密扫描（长随机串/厂商前缀），命中中止等人工确认。
- 排除：Nana 锁定 caption、房间令牌、OAuth/登录态、媒体大文件（单文件 >25MB 跳过告警）。
- 出包打印整包 SHA-256，另存包外；出包后空目录解压演练校验逐文件哈希。
- 备份包绝不公开；上传私有仓/云盘前外部强加密。恢复只还原文件，cron/登录态现查重建。
- 与 tangtang-handover 分工：handover 是交接镜像，本备份是核心状态快照，两者都做。
