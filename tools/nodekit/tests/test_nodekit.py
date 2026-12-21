import base64, json, socket, sys, threading, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
import nodekit


class TestNodeKit(unittest.TestCase):
    def setUp(self):
        self.sample = (Path(__file__).parent.parent / "examples" / "sample-nodes.txt").read_text()

    def test_parse_and_dedupe(self):
        nodes = nodekit.dedupe(nodekit.parse_text(self.sample))
        self.assertEqual(len(nodes), 6)  # 7 lines, one duplicate SS
        self.assertEqual({n.protocol for n in nodes},
                         {"ss", "vmess", "vless", "trojan", "hysteria2", "socks5"})

    def test_base64_subscription_roundtrip(self):
        nodes = nodekit.dedupe(nodekit.parse_text(self.sample))
        blob = nodekit.export_links(nodes, base64_blob=True)
        again = nodekit.dedupe(nodekit.parse_text(blob))
        self.assertEqual({n.fingerprint() for n in again},
                         {n.fingerprint() for n in nodes})

    def test_exports(self):
        nodes = nodekit.dedupe(nodekit.parse_text(self.sample))
        clash = nodekit.export_clash(nodes)
        self.assertIn("proxies:", clash)
        self.assertIn("MATCH,NodeKit", clash)
        sing = json.loads(nodekit.export_singbox(nodes))
        self.assertEqual(len(sing["outbounds"]), 7)  # selector + 6
        self.assertEqual(nodekit.export_wireguard(nodes), "")

    def test_wireguard_conf_roundtrip(self):
        conf = (Path(__file__).parent.parent / "examples" / "sample-wireguard.conf").read_text()
        nodes = nodekit.parse_text(conf)
        self.assertEqual(len(nodes), 1)
        self.assertEqual(nodes[0].protocol, "wireguard")
        out = nodekit.export_wireguard(nodes)
        self.assertIn("[Peer]", out)
        self.assertIn("wg.example.invalid:51820", out)
        self.assertIn("wireguard", nodekit.export_clash(nodes))

    def test_tcp_speed_against_local_server(self):
        srv = socket.socket()
        srv.bind(("127.0.0.1", 0))
        srv.listen(1)
        port = srv.getsockname()[1]
        t = threading.Thread(target=lambda: srv.accept()[0].close(), daemon=True)
        t.start()
        alive = nodekit.Node("socks5", "local", "127.0.0.1", port)
        dead = nodekit.Node("socks5", "dead", "127.0.0.1", 1)
        ranked = nodekit.speed_test([dead, alive], timeout=1.0)
        srv.close()
        self.assertEqual(ranked[0].name, "local")
        self.assertIsNotNone(ranked[0].latency_ms)
        self.assertIsNone(ranked[1].latency_ms)

    def test_masked_hides_credential(self):
        n = nodekit.parse_text(self.sample)[0]
        self.assertNotIn("EXAMPLE-PASSWORD", json.dumps(n.masked()))


if __name__ == "__main__":
    unittest.main()
