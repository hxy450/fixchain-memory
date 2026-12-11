"""重写库里已有经验时，核对原经验点名的接口、属性、类名、常量有没有丢：
从原经验（阅读包里 replaces 指向的 .lesson.md 的「适用情境」「例外与边界」「做法」三节，去掉链接、文件名、哈希和出处括号）
取出这类名字，在新经验 lesson.json 的正文字段里找；找不到的再到同名 .check.md 里找有没有交代：
表四里写明保留在哪（换了说法的写新说法）、合并成了什么，或凭什么删。

    py -3.12 -B -X utf8 scripts/retain.py <输出目录> --memory <经验库阅读包 memory 目录>

退出码 0 = 没有丢、或丢的都在 check.md 里交代了；1 = 有没交代的（逐条列出：补回正文，或在表四写明）；2 = 参数错。
"""
import argparse, json, re, sys
from pathlib import Path

FIELDS = ("title", "when", "description", "unless", "why", "how", "check", "reference")
SECTIONS = ("适用情境", "例外与边界", "做法")
TOKEN = re.compile(r"@?[A-Za-z][A-Za-z0-9]*(?:[._][A-Za-z0-9]+)*")
FILEEXT = re.compile(r"\.(java|kt|xml|json|md|ets|gradle|ts)$")
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
CITE = re.compile(r"[（(][^（）()]*(?:\.java|\.kt|\.xml|\.ets|\.d\.ts|:L?\d+)[^（）()]*[）)]")


def names(text):
    out = set()
    for t in TOKEN.findall(text):
        core = t.lstrip("@").rstrip(".")
        if len(core) < 4 or FILEEXT.search(core) or re.match(r"[0-9a-f]{16,}", core):
            continue
        if (re.search(r"[a-z][A-Z]", core) or "." in core or "_" in core or t.startswith("@")
                or re.fullmatch(r"[A-Z][A-Z0-9_]{3,}", core)):
            out.add(t.rstrip("."))
    return out


def content(old_text):
    body = re.split(r"\n## 来源\s*\n", old_text)[0]
    keep, on = [], False
    for ln in body.splitlines():
        if ln.startswith("## "):
            on = ln[3:].strip() in SECTIONS
            continue
        if on:
            keep.append(ln)
    return CITE.sub("", LINK.sub("", "\n".join(keep)))


def flat(v):
    if isinstance(v, str):
        return v
    if isinstance(v, list):
        return "\n".join(flat(x) for x in v)
    return ""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--memory", required=True)
    a = ap.parse_args()
    out, mem = Path(a.outdir), Path(a.memory)
    if not out.is_dir() or not mem.is_dir():
        print("输出目录或阅读包不存在"); return 2
    bad = 0
    for lj in sorted(out.glob("*.lesson.json")):
        L = json.loads(lj.read_text(encoding="utf-8"))
        rep = L.get("replaces")
        if not rep:
            continue
        old = next(mem.rglob(rep + ".lesson.md"), None)
        if not old:
            print(f"{lj.name}: 阅读包里找不到 {rep}"); continue
        had = names(content(old.read_text(encoding="utf-8")))
        new = "\n".join(flat(L.get(k)) for k in FIELDS)
        chk = lj.with_name(lj.name.replace(".lesson.json", ".check.md"))
        ctext = chk.read_text(encoding="utf-8") if chk.is_file() else ""
        lost = sorted(n for n in had if n not in new)
        silent = [n for n in lost if n not in ctext]
        print(f"{lj.name}（重写 {rep}）：原文点名 {len(had)} 个，新正文缺 {len(lost)} 个，其中 check.md 没交代的 {len(silent)} 个")
        for n in silent:
            print(f"  没交代：{n}")
        bad += len(silent)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
