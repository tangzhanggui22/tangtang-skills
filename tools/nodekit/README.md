# NodeKit — 节点聚合 / 去重 / 测速 / 配置导出

原创小工具，纯 Python 标准库，零依赖。管理**你自己手里**的节点：
解析分享链接与订阅 → 去重 → TCP 连通测速排序 → 导出 Clash / sing-box /
WireGuard / 通用订阅。附本地网页面板和一份审过的资源导航。

> ⚠️ 风险提示：免费/共享节点的流量会经过陌生人的网络，**切勿用它登录重要账号或支付**。
> 本工具不提供任何节点、不抓取任何站点、不做绕验证/接码/刷注册/多账号隔离。

## 快速开始

```bash
# 解析去重（凭据打码显示）
python3 nodekit.py parse examples/sample-nodes.txt

# 去重列表
python3 nodekit.py dedupe examples/sample-nodes.txt

# TCP 测速（只测连通延迟，不经节点发流量）
python3 nodekit.py speed my-nodes.txt --alive-only

# 导出配置
python3 nodekit.py export my-nodes.txt --format clash -o clash.yaml
python3 nodekit.py export my-nodes.txt --format singbox -o singbox.json
python3 nodekit.py export my-wg.conf   --format wireguard -o wg.conf
python3 nodekit.py export my-nodes.txt --format sub        # base64 订阅
python3 nodekit.py export my-nodes.txt --format clash --speed  # 先测速只留活的

# 本地面板（仅 127.0.0.1:8765）
python3 nodekit.py serve
```

输入格式：每行一条 `ss://` `vmess://` `vless://` `trojan://` `hy2://`
`tuic://` `socks5://` `http://` 链接，或整段 base64 订阅，或 WireGuard `.conf` 全文。
也可以从 stdin 读：`cat nodes.txt | python3 nodekit.py dedupe -`。

## 资源导航

`nav/nav.json` 是审过的数据（结论+风险标注），`python3 nav/build_nav.py`
生成静态页 `nav/index.html`，面板里点「资源导航」也能看。

## 审计记录

见 [AUDIT.md](AUDIT.md)：代理/VPN 相关收录逐个审的结论（许可证、机制、做/不做及原因）。

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## 许可证

MIT，见 [LICENSE](LICENSE)。
