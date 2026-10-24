#!/usr/bin/env python3
"""題目(+參考解答) -> 題型公式速查。OpenAI 相容端點，stdlib only.

env: LLM_BASE_URL (預設 http://127.0.0.1:8045/v1), LLM_API_KEY, LLM_MODEL (預設 gemini-3.8-flash)
usage: run.py problems.md [answers.md] [-o out.md]
       run.py --verify cheatsheet.md [-o check.md]
"""
import argparse, json, os, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "templates"


def chat(prompt: str) -> str:
    base = os.environ.get("LLM_BASE_URL", "http://127.0.0.1:8045/v1").rstrip("/")
    key = os.environ.get("LLM_API_KEY")
    if not key:
        sys.exit("LLM_API_KEY not set")
    body = json.dumps({
        "model": os.environ.get("LLM_MODEL", "gemini-3.8-flash"),
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 16000,
    }).encode()
    req = urllib.request.Request(base + "/chat/completions", body, {
        "Content-Type": "application/json", "Authorization": "Bearer " + key})
    d = json.load(urllib.request.urlopen(req, timeout=600))
    c = d["choices"][0]
    if c.get("finish_reason") not in ("stop", None):
        print("WARN finish_reason=", c.get("finish_reason"), file=sys.stderr)
    return c["message"]["content"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("problems", nargs="?")
    ap.add_argument("answers", nargs="?")
    ap.add_argument("-o", "--out", default="cheatsheet.md")
    ap.add_argument("--verify", help="check an existing cheatsheet instead")
    a = ap.parse_args()
    if a.verify:
        out = chat((HERE / "verify.md").read_text() + "\n" + Path(a.verify).read_text())
    else:
        if not a.problems:
            ap.error("problems file required")
        p = (HERE / "prompt.md").read_text() + "\n【題目】\n" + Path(a.problems).read_text()
        if a.answers:
            p += "\n【參考解答】（只用來對答案，輸出時照上面的格式改寫）\n" + Path(a.answers).read_text()
        out = chat(p)
    Path(a.out).write_text(out)
    print(f"wrote {a.out}: {len(out)} chars, '$'={out.count('$')}, backslash={out.count(chr(92))}")


if __name__ == "__main__":
    main()
