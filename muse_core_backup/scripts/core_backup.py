#!/usr/bin/env python3
"""核心备份：默认 dry-run。用法 core_backup.py [root] [--execute] [out.zip]"""
import os, re, sys, json, hashlib, zipfile, fnmatch, tempfile
root = os.path.expanduser(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else os.path.expanduser("~")
execute = "--execute" in sys.argv
out = next((a for a in sys.argv[1:] if a.endswith(".zip")), "/tmp/muse-core-backup.zip")
EXCL = [".env", "*token*", "*secret*", "*.pem", "*.key", "id_rsa*", "*credential*", ".roomtoken"]
INCLUDE = ["SOUL.md", "IDENTITY.md", "USER.md", "MEMORY.md", "AGENTS.md"]
DIRS = ["memory", "workspace/custom-skills"]
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")
files, excluded, hits = [], 0, []
def consider(p):
    global excluded
    name = os.path.basename(p).lower()
    if any(fnmatch.fnmatch(name, pat) for pat in EXCL):
        excluded += 1; return
    if os.path.getsize(p) > 25 * 1024 * 1024:
        print("skip >25MB:", os.path.relpath(p, root)); return
    try:
        txt = open(p, encoding="utf-8", errors="ignore").read()
        if SECRET.search(txt): hits.append(os.path.relpath(p, root))
    except OSError: pass
    files.append(p)
for f in INCLUDE:
    p = os.path.join(root, f)
    if os.path.isfile(p): consider(p)
for d in DIRS:
    for dp, dns, fns in os.walk(os.path.join(root, d)):
        dns[:] = [x for x in dns if x not in (".git", "__pycache__")]
        for fn in fns: consider(os.path.join(dp, fn))
print(f"files={len(files)} excluded_credential_names={excluded} secret_hits={hits}")
if hits: print("ABORT: 疑似秘密命中，人工确认后再跑"); sys.exit(2)
if not execute:
    print("dry-run only; 加 --execute 出包"); sys.exit(0)
manifest = {}
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for p in files:
        rel = os.path.relpath(p, root)
        manifest[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
        z.write(p, rel)
    z.writestr("MANIFEST.json", json.dumps(manifest, indent=1))
print("zip:", out, "sha256:", hashlib.sha256(open(out, "rb").read()).hexdigest())
with tempfile.TemporaryDirectory() as td:
    with zipfile.ZipFile(out) as z: z.extractall(td)
    bad = [r for r, h in manifest.items()
           if hashlib.sha256(open(os.path.join(td, r), "rb").read()).hexdigest() != h]
    print("drill:", "OK" if not bad else f"FAIL {bad}")
