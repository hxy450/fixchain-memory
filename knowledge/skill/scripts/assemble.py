"""把本 skill 写出的经验（输出目录里成对的 <名字>.lesson.json、<名字>.knowledge.json）拼成阅读包格式的经验文件和知识文件，
好用 check.py、render.py 检查和渲染。只写 <输出目录>/_assembled/，不动别处。

    py -3.12 -B -X utf8 scripts/assemble.py <输出目录> --store <store 目录，下面有 cases/>

写出 _assembled/memory/<topic>/lesson-<id>.lesson.md 和 _assembled/knowledge/lesson-<id>.json，打印「名字 -> 经验号」。
经验号：重写库里已有经验的（replaces 写了经验号）沿用它；新建的用标题算一个临时号（apply 时作者脚本另定正式号）。
之后：
    py -3.12 -B -X utf8 scripts/check.py <输出目录>/_assembled/knowledge --memory <输出目录>/_assembled/memory --require-new --docs <文档同步目录> --app-name … --sources …
    py -3.12 -B -X utf8 scripts/render.py <输出目录>/_assembled/knowledge --memory <输出目录>/_assembled/memory --out <输出目录>/_assembled/rendered
退出码 0 = 都拼好；1 = 有文件缺键或卡对不上（逐条列出）；2 = 参数错。
"""
import argparse, hashlib, json, os, re, shutil, sys
from pathlib import Path

NEED = ("title", "topic", "when", "description", "why", "how", "evidence")


def card_file(cases, case, rev):
    d = cases / case
    if not d.is_dir():
        return None, f"卡 {case} 不在 {cases}"
    files = sorted(d.glob("*.json"))
    if rev:
        f = d / f"{rev}.json"
        return (f, None) if f.is_file() else (None, f"卡 {case} 没有版本 {rev}")
    if len(files) == 1:
        return files[0], None
    return None, f"卡 {case} 有 {len(files)} 个版本，evidence 里写 revision"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--store", required=True)
    a = ap.parse_args()
    out, cases = Path(a.outdir), Path(a.store) / "cases"
    if not out.is_dir() or not cases.is_dir():
        print("输出目录或 store/cases 不存在"); return 2
    asm = out / "_assembled"
    if asm.exists():
        shutil.rmtree(asm)
    (asm / "knowledge").mkdir(parents=True)
    errs = []
    for lf in sorted(out.glob("*.lesson.json")):
        name = lf.name[: -len(".lesson.json")]
        kf = out / f"{name}.knowledge.json"
        try:
            L = json.loads(lf.read_text(encoding="utf-8"))
            K = json.loads(kf.read_text(encoding="utf-8")) if kf.is_file() else None
        except Exception as e:
            errs.append(f"{name}: JSON 读不了：{e}"); continue
        miss = [k for k in NEED if not L.get(k)]
        if miss:
            errs.append(f"{name}: 缺 {', '.join(miss)}")
        if K is None:
            errs.append(f"{name}: 没有 {name}.knowledge.json"); continue
        if miss:
            continue
        lid = L.get("replaces") or "lesson-" + hashlib.sha1(L["title"].encode("utf-8")).hexdigest()[:20]
        if not re.fullmatch(r"lesson-[0-9a-f]{20}", lid):
            errs.append(f"{name}: replaces 不是完整经验号"); continue
        ldir = asm / "memory" / L["topic"].strip("/")
        ldir.mkdir(parents=True, exist_ok=True)
        src = []
        for ev in L["evidence"]:
            f, err = card_file(cases, ev.get("case", ""), ev.get("revision"))
            if err:
                errs.append(f"{name}: {err}"); continue
            rel = os.path.relpath(f, ldir).replace(os.sep, "/")
            src.append(f"- [{ev['case']}]({rel}) · 结论：{', '.join(ev.get('claims') or ['diagnosis'])}\n  卡片版本：`{f.stem}`")
        parts = [f"# {L['title'].strip()}", f"ID：`{lid}` · 版本：1", "[本主题](index.md)",
                 "## 何时使用", L["when"].strip(), "## 适用情境", L["description"].strip()]
        if L.get("unless"):
            parts += ["## 例外与边界", "\n".join(f"- {u.strip()}" for u in L["unless"])]
        parts += ["## 原因", L["why"].strip(), "## 做法", "\n".join(f"{i}. {h.strip()}" for i, h in enumerate(L["how"], 1))]
        if L.get("check"):
            parts += ["## 可选检查", "\n".join(f"- {c.strip()}" for c in L["check"])]
        if L.get("reference"):
            parts += ["## 参考", "\n".join(f"- {r.strip()}" for r in L["reference"])]
        parts += [f"来源支持：{len(L['evidence'])} 张卡", "## 来源（按需复核）", "\n".join(src)]
        (ldir / f"{lid}.lesson.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
        K["id"] = lid
        K.setdefault("changes", [])
        (asm / "knowledge" / f"{lid}.json").write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{name} -> {lid}" + ("（重写库里已有的）" if L.get("replaces") else "（新建，临时号）"))
    for e in errs:
        print("错：" + e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
