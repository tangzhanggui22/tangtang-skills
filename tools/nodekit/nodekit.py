#!/usr/bin/env python3
"""NodeKit — 节点聚合 / 去重 / TCP 测速 / 配置导出（原创实现，纯标准库）。

只做通用网络工具：管理你自己手里的节点链接，解析、去重、测 TCP 连通延迟，
导出 Clash / sing-box / WireGuard / 通用订阅格式。不抓取任何站点，不提供节点，
不做绕验证、接码、刷注册、多账号隔离。

风险提示：免费/共享节点的流量会经过陌生人的网络，切勿用它登录重要账号或支付。
"""
import argparse, base64, configparser, hashlib, io, json, re, socket, sys, time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field, asdict
from urllib.parse import urlparse, parse_qs, unquote, quote

SUPPORTED = {"ss", "vmess", "vless", "trojan", "hysteria2", "hy2", "tuic",
             "socks", "socks5", "http", "https", "wireguard"}


@dataclass
class Node:
    protocol: str
    name: str
    server: str
    port: int
    credential: str = ""          # password / uuid / private key
    extra: dict = field(default_factory=dict)
    latency_ms: float | None = None

    def fingerprint(self) -> str:
        raw = f"{self.protocol}|{self.server.lower()}|{self.port}|{self.credential}"
        return hashlib.sha256(raw.encode()).hexdigest()[:16]

    def masked(self) -> dict:
        d = asdict(self)
        d["credential"] = (self.credential[:3] + "***") if self.credential else ""
        d["fingerprint"] = self.fingerprint()
        return d


def _b64decode(s: str) -> bytes:
    s = s.strip().replace("-", "+").replace("_", "/")
    s += "=" * (-len(s) % 4)
    return base64.b64decode(s)


def _name(fragment: str, fallback: str) -> str:
    n = unquote(fragment or "").strip()
    return n or fallback


def parse_link(link: str) -> Node | None:
    link = link.strip()
    if not link or link.startswith("#"):
        return None
    scheme = link.split("://", 1)[0].lower() if "://" in link else ""
    if scheme not in SUPPORTED:
        return None
    try:
        if scheme == "vmess":
            data = json.loads(_b64decode(link[8:]).decode("utf-8", "replace"))
            return Node("vmess", str(data.get("ps") or data.get("add", "vmess")),
                        str(data["add"]), int(data["port"]), str(data.get("id", "")),
                        {"alter_id": int(data.get("aid") or 0),
                         "cipher": data.get("scy") or "auto",
                         "network": data.get("net") or "tcp",
                         "tls": (data.get("tls") or "") == "tls",
                         "sni": data.get("sni") or data.get("host") or "",
                         "path": data.get("path") or "",
                         "host": data.get("host") or ""})
        u = urlparse(link)
        host, port = u.hostname or "", u.port or 0
        if not host or not port:
            return None
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        name = _name(u.fragment, f"{scheme}-{host}")
        if scheme == "ss":
            userinfo = unquote(u.username or "")
            if u.password:
                method, password = userinfo, unquote(u.password)
            else:  # legacy: whole userinfo is base64(method:password)
                decoded = _b64decode(userinfo).decode("utf-8", "replace")
                method, _, password = decoded.partition(":")
            return Node("ss", name, host, port, password, {"cipher": method})
        if scheme in ("vless", "trojan", "tuic"):
            return Node(scheme, name, host, port, unquote(u.username or ""),
                        {"sni": q.get("sni", ""), "network": q.get("type", "tcp"),
                         "security": q.get("security", ""),
                         "flow": q.get("flow", ""), "path": q.get("path", ""),
                         "host": q.get("host", ""),
                         "password": unquote(u.password or "")})
        if scheme in ("hysteria2", "hy2"):
            return Node("hysteria2", name, host, port, unquote(u.username or ""),
                        {"sni": q.get("sni", ""), "insecure": q.get("insecure", "")})
        if scheme in ("socks", "socks5", "http", "https"):
            proto = "socks5" if scheme.startswith("socks") else "http"
            return Node(proto, name, host, port, unquote(u.password or ""),
                        {"username": unquote(u.username or "")})
    except Exception:
        return None
    return None


def parse_wireguard_conf(text: str) -> list[Node]:
    cp = configparser.ConfigParser(interpolation=None)
    cp.optionxform = str
    try:
        cp.read_string(text)
    except configparser.Error:
        return []
    if not cp.has_section("Interface"):
        return []
    iface = dict(cp["Interface"])
    nodes = []
    for section in cp.sections():
        if section.lower() != "peer":
            continue
        peer = dict(cp[section])
        endpoint = peer.get("Endpoint", "")
        host, _, port = endpoint.rpartition(":")
        if not host or not port.isdigit():
            continue
        nodes.append(Node("wireguard", f"wireguard-{host}", host.strip("[]"),
                          int(port), iface.get("PrivateKey", ""),
                          {"public_key": peer.get("PublicKey", ""),
                           "preshared_key": peer.get("PresharedKey", ""),
                           "address": iface.get("Address", ""),
                           "dns": iface.get("DNS", ""),
                           "allowed_ips": peer.get("AllowedIPs", "0.0.0.0/0"),
                           "mtu": iface.get("MTU", "")}))
    return nodes


def parse_text(text: str) -> list[Node]:
    text = text.strip()
    if not text:
        return []
    if "[Interface]" in text and "[Peer]" in text:
        return parse_wireguard_conf(text)
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    nodes = [n for n in (parse_link(ln) for ln in lines) if n]
    if not nodes and len(lines) == 1:  # whole-blob base64 subscription
        try:
            decoded = _b64decode(lines[0]).decode("utf-8", "replace")
            nodes = [n for n in (parse_link(ln) for ln in decoded.splitlines()) if n]
        except Exception:
            pass
    return nodes


def dedupe(nodes: list[Node]) -> list[Node]:
    seen, out = {}, []
    for n in nodes:
        fp = n.fingerprint()
        if fp not in seen:
            seen[fp] = n
            out.append(n)
    return out


def tcp_latency(server: str, port: int, timeout: float = 3.0) -> float | None:
    start = time.perf_counter()
    try:
        with socket.create_connection((server, port), timeout=timeout):
            return round((time.perf_counter() - start) * 1000, 1)
    except OSError:
        return None


def speed_test(nodes: list[Node], timeout: float = 3.0, workers: int = 16) -> list[Node]:
    """TCP connect latency only — no traffic is sent through the node."""
    with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        results = list(ex.map(lambda n: tcp_latency(n.server, n.port, timeout), nodes))
    for n, lat in zip(nodes, results):
        n.latency_ms = lat
    return sorted(nodes, key=lambda n: (n.latency_ms is None, n.latency_ms or 0))


# ---------- exporters ----------

def to_link(n: Node) -> str:
    name = quote(n.name)
    if n.protocol == "ss":
        userinfo = base64.urlsafe_b64encode(
            f"{n.extra.get('cipher','aes-256-gcm')}:{n.credential}".encode()).decode().rstrip("=")
        return f"ss://{userinfo}@{n.server}:{n.port}#{name}"
    if n.protocol == "vmess":
        data = {"v": "2", "ps": n.name, "add": n.server, "port": str(n.port),
                "id": n.credential, "aid": str(n.extra.get("alter_id", 0)),
                "scy": n.extra.get("cipher", "auto"), "net": n.extra.get("network", "tcp"),
                "type": "none", "host": n.extra.get("host", ""), "path": n.extra.get("path", ""),
                "tls": "tls" if n.extra.get("tls") else "", "sni": n.extra.get("sni", "")}
        return "vmess://" + base64.b64encode(json.dumps(data).encode()).decode()
    if n.protocol in ("vless", "trojan", "tuic", "hysteria2"):
        scheme = "hy2" if n.protocol == "hysteria2" else n.protocol
        qs = "&".join(f"{k}={quote(str(v))}" for k, v in
                      (("sni", n.extra.get("sni")), ("type", n.extra.get("network")),
                       ("security", n.extra.get("security")), ("flow", n.extra.get("flow")),
                       ("path", n.extra.get("path")), ("host", n.extra.get("host")))
                      if v)
        auth = quote(n.credential, safe="")
        if n.extra.get("password"):
            auth += ":" + quote(n.extra["password"], safe="")
        return f"{scheme}://{auth}@{n.server}:{n.port}" + (f"?{qs}" if qs else "") + f"#{name}"
    if n.protocol in ("socks5", "http"):
        auth = ""
        if n.extra.get("username"):
            auth = quote(n.extra["username"], safe="")
            if n.credential:
                auth += ":" + quote(n.credential, safe="")
            auth += "@"
        return f"{n.protocol}://{auth}{n.server}:{n.port}#{name}"
    return ""  # wireguard has no share-link form here; use conf export


def export_links(nodes, base64_blob=False):
    links = [to_link(n) for n in nodes]
    links = [ln for ln in links if ln]
    text = "\n".join(links) + ("\n" if links else "")
    return base64.b64encode(text.encode()).decode() + "\n" if base64_blob else text


def _yaml_str(v) -> str:
    return json.dumps(str(v), ensure_ascii=False)


def export_clash(nodes) -> str:
    lines = ["proxies:"]
    for n in nodes:
        lines.append(f"  - name: {_yaml_str(n.name)}")
        lines.append(f"    type: {n.protocol if n.protocol != 'ss' else 'ss'}")
        lines.append(f"    server: {_yaml_str(n.server)}")
        lines.append(f"    port: {n.port}")
        if n.protocol == "ss":
            lines.append(f"    cipher: {_yaml_str(n.extra.get('cipher','aes-256-gcm'))}")
            lines.append(f"    password: {_yaml_str(n.credential)}")
        elif n.protocol in ("vmess", "vless"):
            lines.append(f"    uuid: {_yaml_str(n.credential)}")
            if n.protocol == "vmess":
                lines.append(f"    alterId: {n.extra.get('alter_id',0)}")
                lines.append(f"    cipher: {_yaml_str(n.extra.get('cipher','auto'))}")
            if n.extra.get("tls") or n.extra.get("security") == "tls":
                lines.append("    tls: true")
            if n.extra.get("sni"):
                lines.append(f"    servername: {_yaml_str(n.extra['sni'])}")
            lines.append(f"    network: {_yaml_str(n.extra.get('network','tcp'))}")
        elif n.protocol in ("trojan", "hysteria2"):
            lines.append(f"    password: {_yaml_str(n.credential)}")
            if n.extra.get("sni"):
                lines.append(f"    sni: {_yaml_str(n.extra['sni'])}")
        elif n.protocol == "wireguard":
            lines.append(f"    private-key: {_yaml_str(n.credential)}")
            lines.append(f"    public-key: {_yaml_str(n.extra.get('public_key',''))}")
            if n.extra.get("address"):
                lines.append(f"    ip: {_yaml_str(n.extra['address'].split(',')[0].strip())}")
            lines.append("    udp: true")
        elif n.protocol in ("socks5", "http"):
            if n.extra.get("username"):
                lines.append(f"    username: {_yaml_str(n.extra['username'])}")
            if n.credential:
                lines.append(f"    password: {_yaml_str(n.credential)}")
    names = ", ".join(_yaml_str(n.name) for n in nodes)
    lines += ["proxy-groups:",
              '  - name: "NodeKit"',
              "    type: select",
              f"    proxies: [{names}]",
              "rules:", "  - MATCH,NodeKit", ""]
    return "\n".join(lines)


def export_singbox(nodes) -> str:
    outbounds = []
    for n in nodes:
        ob = {"type": n.protocol, "tag": n.name,
              "server": n.server, "server_port": n.port}
        if n.protocol == "ss":
            ob.update(method=n.extra.get("cipher", "aes-256-gcm"), password=n.credential)
        elif n.protocol in ("vmess", "vless"):
            ob["uuid"] = n.credential
            if n.extra.get("tls") or n.extra.get("security") == "tls":
                ob["tls"] = {"enabled": True, "server_name": n.extra.get("sni", "")}
        elif n.protocol in ("trojan", "hysteria2", "tuic"):
            ob["password"] = n.extra.get("password") or n.credential
            ob["tls"] = {"enabled": True, "server_name": n.extra.get("sni", "")}
            if n.protocol == "tuic":
                ob["uuid"] = n.credential
        elif n.protocol == "wireguard":
            ob.update(private_key=n.credential,
                      peer_public_key=n.extra.get("public_key", ""),
                      local_address=[a.strip() for a in n.extra.get("address", "").split(",") if a.strip()])
        elif n.protocol in ("socks5", "http"):
            ob["type"] = "socks" if n.protocol == "socks5" else "http"
            if n.extra.get("username"):
                ob["username"] = n.extra["username"]
            if n.credential:
                ob["password"] = n.credential
        outbounds.append(ob)
    doc = {"outbounds": [{"type": "selector", "tag": "NodeKit",
                          "outbounds": [n.name for n in nodes]}] + outbounds}
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def export_wireguard(nodes) -> str:
    chunks = []
    for n in nodes:
        if n.protocol != "wireguard":
            continue
        lines = [f"# {n.name}", "[Interface]",
                 f"PrivateKey = {n.credential}"]
        if n.extra.get("address"):
            lines.append(f"Address = {n.extra['address']}")
        if n.extra.get("dns"):
            lines.append(f"DNS = {n.extra['dns']}")
        if n.extra.get("mtu"):
            lines.append(f"MTU = {n.extra['mtu']}")
        lines += ["", "[Peer]", f"PublicKey = {n.extra.get('public_key','')}"]
        if n.extra.get("preshared_key"):
            lines.append(f"PresharedKey = {n.extra['preshared_key']}")
        lines += [f"Endpoint = {n.server}:{n.port}",
                  f"AllowedIPs = {n.extra.get('allowed_ips','0.0.0.0/0')}", ""]
        chunks.append("\n".join(lines))
    return "\n".join(chunks)


EXPORTERS = {"links": lambda ns: export_links(ns),
             "sub": lambda ns: export_links(ns, base64_blob=True),
             "clash": export_clash, "singbox": export_singbox,
             "wireguard": export_wireguard}


def read_input(path: str | None) -> str:
    if path and path != "-":
        with open(path, encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="nodekit", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("parse", "dedupe", "speed", "export"):
        p = sub.add_parser(name)
        p.add_argument("input", nargs="?", default="-", help="节点文件，- 为 stdin")
        if name == "speed":
            p.add_argument("--timeout", type=float, default=3.0)
            p.add_argument("--workers", type=int, default=16)
            p.add_argument("--alive-only", action="store_true")
        if name == "export":
            p.add_argument("--format", choices=sorted(EXPORTERS), default="clash")
            p.add_argument("--speed", action="store_true", help="先测速排序再导出")
            p.add_argument("-o", "--output")
    p = sub.add_parser("serve", help="本地网页面板（仅 127.0.0.1）")
    p.add_argument("--port", type=int, default=8765)
    args = ap.parse_args(argv)

    if args.cmd == "serve":
        from panel import serve
        serve(args.port)
        return 0

    nodes = dedupe(parse_text(read_input(args.input)))
    if args.cmd == "parse":
        print(json.dumps([n.masked() for n in nodes], ensure_ascii=False, indent=2))
    elif args.cmd == "dedupe":
        for n in nodes:
            print(f"{n.protocol}\t{n.server}:{n.port}\t{n.name}\t{n.fingerprint()}")
        print(f"# {len(nodes)} unique nodes", file=sys.stderr)
    elif args.cmd == "speed":
        nodes = speed_test(nodes, args.timeout, args.workers)
        for n in nodes:
            if args.alive_only and n.latency_ms is None:
                continue
            lat = f"{n.latency_ms}ms" if n.latency_ms is not None else "timeout"
            print(f"{lat}\t{n.protocol}\t{n.server}:{n.port}\t{n.name}")
    elif args.cmd == "export":
        if args.speed:
            nodes = [n for n in speed_test(nodes) if n.latency_ms is not None]
        out = EXPORTERS[args.format](nodes)
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(out)
            print(f"wrote {args.output} ({len(nodes)} nodes)", file=sys.stderr)
        else:
            sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
