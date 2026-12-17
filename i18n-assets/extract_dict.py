# -*- coding: utf-8 -*-
"""A：從 baseline vs 現況萃取「簡體串→繁體串」專案映射字典。
輸出：
  s2tw-project-dict.txt      OpenCC 自訂詞匯格式（簡 繁 每行一對，拼在 s2twp 前）
  s2tw-project-dict-human.md 人讀版（檔名/行號/上下文/用途猜測）
  extract-stats.json         統計數據
"""
import difflib, json, os, re, sys

BASE = r"C:\Users\hepha\AppData\Local\Temp\opencode\dashi-pre-i18n"
WORK = r"C:\Users\hepha\AppData\Local\Temp\opencode\dashi-work"
OUT = os.path.dirname(os.path.abspath(__file__))
EXCL_DIRS = {"node_modules", "dist", ".data", ".git", ".venv", "__pycache__"}
EXCL_FILES = {"taskboard.sqlite", "taskboard.sqlite-shm", "taskboard.sqlite-wal"}

CJK = lambda s: any("\u4e00" <= c <= "\u9fff" for c in s)

def iter_rel(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCL_DIRS]
        for fn in filenames:
            if fn in EXCL_FILES:
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace("\\", "/")
            if re.search(r"\.(png|jpg|jpeg|gif|ico|woff2?|ttf|eot|zip|node)$", rel, re.I):
                continue
            yield rel

def read_lines(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read().split("\n")
    except Exception:
        return None

# ---------- pass 1：變更檔案 & 行對齊 ----------
changed_files = []
pairs = []          # (old_line, new_line, rel, lineno_old, lineno_new)
added_lines = []    # (new_line, rel, lineno_new) 有中文的新增行
removed_lines = []  # (old_line, rel, lineno_old)

rels_base = {r: None for r in iter_rel(BASE)}
for rel in sorted(set(rels_base) | set(iter_rel(WORK))):
    if rel.startswith("i18n-assets/"):
        continue
    pb = os.path.join(BASE, rel.replace("/", "\\"))
    pw = os.path.join(WORK, rel.replace("/", "\\"))
    a = read_lines(pb) if os.path.isfile(pb) else None
    b = read_lines(pw) if os.path.isfile(pw) else None
    if a is None and b is None:
        continue
    if a is not None and b is not None and a == b:
        continue
    changed_files.append(rel)
    if a is None or b is None:
        continue
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace":
            n = min(i2 - i1, j2 - j1)
            for k in range(n):
                pairs.append((a[i1 + k], b[j1 + k], rel, i1 + k + 1, j1 + k + 1))
            for k in range(n, i2 - i1):
                removed_lines.append((a[i1 + k], rel, i1 + k + 1))
            for k in range(n, j2 - j1):
                added_lines.append((b[j1 + k], rel, j1 + k + 1))
        elif tag == "delete":
            for k in range(i1, i2):
                removed_lines.append((a[k], rel, k + 1))
        elif tag == "insert":
            for k in range(j1, j2):
                added_lines.append((b[k], rel, k + 1))

# ---------- pass 2：行對 → 字元級映射塊 ----------
def char_blocks(s, t):
    """把 s→t 的差異切成 (舊片段, 新片段) 塊（連續 non-equal 合併）。"""
    sm = difflib.SequenceMatcher(None, s, t, autojunk=False)
    blocks, cur_s, cur_t = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            if cur_s:
                blocks.append(("".join(cur_s), "".join(cur_t)))
                cur_s, cur_t = [], []
        else:
            cur_s.append(s[i1:i2])
            cur_t.append(t[j1:j2])
    if cur_s:
        blocks.append(("".join(cur_s), "".join(cur_t)))
    return blocks

entries = {}  # (s,t) -> count
examples = {} # (s,t) -> list of (rel, lo, ln, oldline, newline)
for (s, t, rel, lo, ln) in pairs:
    if s == t:
        continue
    for (os_, ot) in char_blocks(s, t):
        if not os_ or not ot or os_ == ot:
            continue
        if not CJK(os_):
            continue  # 純 ASCII/標點差異＝程式碼變動，不是翻譯
        entries[(os_, ot)] = entries.get((os_, ot), 0) + 1
        examples.setdefault((os_, ot), []).append((rel, lo, ln, s.strip()[:90], t.strip()[:90]))

# 併入人工覆寫（由 diff 天然捕獲，這裡僅統計與驗證）
ranked = sorted(entries.items(), key=lambda kv: (-kv[1], kv[0]))

# ---------- 輸出 1：OpenCC 詞匯 ----------
with open(os.path.join(OUT, "s2tw-project-dict.txt"), "w", encoding="utf-8", newline="\n") as f:
    for (s, t), n in ranked:
        f.write(f"{s} {t}\n")

# ---------- 輸出 2：人讀版 ----------
def guess(line):
    l = line.strip()
    if re.search(r"(===|!==|==|!=|=>|::|\bconst\b|\blet\b|\bvar\b|\(\)|\{\}|\[\]|;\s*$|;$)", l):
        return "code/logic"
    if re.search(r"(SELECT|INSERT|UPDATE|DELETE |CREATE |sqlite|PRAGMA)", l, re.I):
        return "sql/db"
    if re.search(r"['\"`].*['\"`]|>.*<|text-|className|title=|label|placeholder|aria-", l):
        return "ui-string?"
    return "prose?"

with open(os.path.join(OUT, "s2tw-project-dict-human.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# dashi-taskboard 繁體化專案字典（人讀版）\n\n")
    f.write(f"- 萃取來源：`dashi-pre-i18n`（簡體版）vs `dashi-work`（繁體版），無 s2twp 全庫掃描\n")
    f.write(f"- 變更檔案數：**{len(changed_files)}**；差異行對：**{len(pairs)}**；映射條目：**{len(ranked)}**\n")
    f.write(f"- 新增含中文行：**{len(added_lines)}**；刪除含中文行：**{len(removed_lines)}**\n")
    f.write("- `用途猜測` 是啟發式（給人審這串是給人看還是給機器比），非判準\n\n")
    f.write("## 對照表（繁 → 出現次數）\n\n")
    f.write("| # | 簡體串 | 繁體串 | 次數 | 首例檔案:行 | 用途猜測 |\n|---|--------|--------|------|-------------|----------|\n")
    for idx, ((s, t), n) in enumerate(ranked, 1):
        ex = examples[(s, t)][0]
        se = s.replace("|", "\\|"); te = t.replace("|", "\\|")
        f.write(f"| {idx} | `{se}` | `{te}` | {n} | {ex[0]}:{ex[2]} | {guess(ex[3])} |\n")
    f.write("\n## 逐條上下文（節錄）\n\n")
    for idx, ((s, t), n) in enumerate(ranked, 1):
        f.write(f"### {idx}. `{s}` → `{t}`（{n} 次）\n\n")
        for ex in examples[(s, t)][:6]:
            f.write(f"- {ex[0]}:{ex[2]}\n  - 舊：`{ex[3]}`\n  - 新：`{ex[4]}`\n")
        if n > 6:
            f.write(f"- …另 {n-6} 處同條目\n")
        f.write("\n")

# ---------- 輸出 3：統計 ----------
added_cjk = [x for x in added_lines if CJK(x[0])]
removed_cjk = [x for x in removed_lines if CJK(x[0])]
stats = {
    "changed_files": len(changed_files),
    "changed_file_list": changed_files,
    "diff_line_pairs": len(pairs),
    "mapping_entries": len(ranked),
    "added_lines_total": len(added_lines),
    "added_lines_with_cjk": len(added_cjk),
    "removed_lines_total": len(removed_lines),
    "removed_lines_with_cjk": len(removed_cjk),
    "top20": [{"s": s, "t": t, "n": n} for (s, t), n in ranked[:20]],
    "added_cjk_sample": [{"rel": r, "line": l, "no": n_} for (l, r, n_) in added_cjk[:40]],
    "removed_cjk_sample": [{"rel": r, "line": l, "no": n_} for (l, r, n_) in removed_cjk[:40]],
}
with open(os.path.join(OUT, "extract-stats.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(stats, f, ensure_ascii=False, indent=1)

print(f"changed_files={len(changed_files)} line_pairs={len(pairs)} entries={len(ranked)} "
      f"added_cjk={len(added_cjk)} removed_cjk={len(removed_cjk)}")
print("top10:")
for (s, t), n in ranked[:10]:
    print(f"  {s} -> {t}  x{n}")