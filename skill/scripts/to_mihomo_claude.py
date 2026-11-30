#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""claude-anthropic.list → claude-anthropic.yaml：逐条复制成 mihomo classical payload。

与 to_mihomo_ai.py 同口径（逐条复制、不改写形态）。与 AI 集的差别：
  · 含 IP-CIDR / IP-CIDR6 / IP-ASN / PROCESS-NAME ⇒ 引用方必须用 **classical**
    （domain 行为下 IP 与 PROCESS-NAME 不可用）。
  · 规则行里的 `no-resolve` 是 Surge 写法；mihomo classical 的 IP 规则同样接受 `no-resolve`，
    故原样保留（`IP-CIDR,1.2.3.0/24,no-resolve`）。

用法：
    python skill/scripts/to_mihomo_claude.py            # 生成
    python skill/scripts/to_mihomo_claude.py --check    # 只查是否最新
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

for _s in ("stdout", "stderr"):
    _f = getattr(sys, _s, None)
    if _f is not None and hasattr(_f, "reconfigure"):
        try:
            _f.reconfigure(encoding="utf-8", errors="replace")
        except (ValueError, OSError):
            pass

ROOT = Path(__file__).resolve().parents[2]

HEADER = '''# claude-anthropic.yaml
# ⚠️ 由 skill/scripts/to_mihomo_claude.py 从 claude-anthropic.list 生成，请勿手工编辑。
#    真源链：claude_sources/（5 份上游快照）→ build_claude.py → claude-anthropic.list → 本文件。
#
# 条数：%d
# 格式：mihomo rule-provider（format: yaml / behavior: classical）
#
# ⚠️ 含 IP-CIDR / IP-ASN / PROCESS-NAME，必须用 classical；domain 行为下它们不可用。
#########################################
'''


def read_rules(path: Path) -> list[str]:
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        out.append(s)
    return out


def render(rules: list[str]) -> str:
    body = "payload:\n" + "".join("  - '%s'\n" % r.replace("'", "''") for r in rules)
    return (HEADER % len(rules)) + "\n" + body


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT / "claude-anthropic.list"))
    ap.add_argument("--out", default=str(ROOT / "claude-anthropic.yaml"))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    src, out = Path(a.src), Path(a.out)
    if not src.is_file():
        print("❌ 真源缺失：%s" % src)
        return 2
    rules = read_rules(src)
    want = render(rules)
    have = out.read_text(encoding="utf-8") if out.is_file() else None

    if have == want:
        print("  OK %s（%d 条，已是最新）" % (out.name, len(rules)))
        return 0
    if a.check:
        print("❌ %s 已过期 —— 真源 %s 有更新，重建" % (out.name, src.name))
        return 1
    out.write_text(want, encoding="utf-8", newline="\n")
    print("  ++ %s ← %s（%d 条）" % (out.name, src.name, len(rules)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
