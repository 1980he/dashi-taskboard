# -*- coding: utf-8 -*-
"""驗證：專案字典（最長匹配）→ s2twp，能否重現 dashi-work 的繁體行。
同時輸出：人工覆寫清單（s2twp 裸轉 ≠ 現況的差異）。"""
import difflib, json, os, re, sys

sys.path.insert(0, r"C:\Users\hepha\AppData\Local\Temp\opencode\opencc-pylib")
from opencc import OpenCC

BASE = r"C:\Users\hepha\AppData\Local\Temp\opencode\dashi-pre-i18n"
WORK = r"C:\Users\hepha\AppData\Local\Temp\opencode\dashi-work"
ASSETS = os.path.dirname(os.path.abspath(__file__))
EXCL_DIRS = {"node_modules", "dist", ".data", ".git", ".venv", "__pycache__"}
EXCL_FILES = {"taskboard.sqlite", "taskboard.sqlite-shm", "taskboard.sqlite-wal"}

dic = {}
for line in open(os.path.join(ASSETS, "s2tw-project-dict.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"):
        continue
    parts = line.split(" ")
    if len(parts) >= 2:
        s, t = parts[0], parts[1]
        if s not in dic or len(s) > len(dic[s]):
            dic[s] = t
keys = sorted(dic.keys(), key=len, reverse=True)

def apply_dict(text):
    out, i = [], 0
    while i < len(text):
        for k in keys:
            if k and text.startswith(k, i):
                out.append(dic[k]); i += len(k); break
        else:
            out.append(text[i]); i += 1
    return "".join(out)

def replay(text):
    return OpenCC("s2twp").convert(apply_dict(text))

# 收集所有行對
def iter_files(root):
    for dp, dn, fns in os.walk(root):
        dn[:] = [d for d in dn if d not in EXCL_DIRS]
        for fn in fns:
            if fn in EXCL_FILES: continue
            full = os.path.join(dp, fn); rel = os.path.relpath(full, root).replace("\\", "/")
            if re.search(r"\.(png|jpg|jpeg|gif|ico|woff2?|ttf|eot|zip)$", rel, re.I): continue
            yield rel

def read(p):
    try: return open(p, encoding="utf-8", errors="replace").read().split("\n")
    except Exception: return None

pairs, added = [], []
for rel in sorted(set(iter_files(BASE)) | set(iter_files(WORK))):
    if rel.startswith("i18n-assets/"):
        continue
    a = read(os.path.join(BASE, rel.replace("/", "\\")))
    b = read(os.path.join(WORK, rel.replace("/", "\\")))
    if a is None or b is None or a == b:
        continue
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        if tag == "replace":
            for k in range(min(i2-i1, j2-j1)):
                pairs.append((a[i1+k], b[j1+k], rel, i1+k+1))
            for k in range(min(i2-i1, j2-j1), j2-j1):
                added.append((b[j1+k], rel, j1+k+1))
        elif tag == "insert":
            for k in range(j1, j2):
                added.append((b[k], rel, k+1))

ok = miss = 0
mismatches = []
for (s, t, rel, ln) in pairs:
    if s == t: continue
    got = replay(s)
    if got == t: ok += 1
    else:
        miss += 1
        # 診斷：是 s2twp 過度轉換（人工修回）還是別的
        bare = OpenCC("s2twp").convert(s)
        mismatches.append({"rel": rel, "ln": ln, "old": s.strip()[:120], "new": t.strip()[:120],
                           "replay": got.strip()[:120], "s2twp_bare": bare.strip()[:120],
                           "reason": "人工覆寫（s2twp 裸轉≠現況）" if bare != t else "其它"})

out = {"pairs_total": len(pairs), "replay_exact": ok, "replay_mismatch": miss,
       "mismatches": mismatches, "added_lines": len(added)}
with open(os.path.join(ASSETS, "verify-replay.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"pairs={len(pairs)} replay_exact={ok} mismatch={miss}")
for m in mismatches[:15]:
    print(f"- {m['rel']}:{m['ln']} reason={m['reason']}\n  舊: {m['old']}\n  新: {m['new']}\n  s2twp裸轉: {m['s2twp_bare']}")