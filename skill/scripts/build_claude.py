#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Claude/Anthropic 专属整合生成器：claude_sources/ 的 5 份上游快照 → claude-anthropic.list。

定位：这是一个 **vendor 专属包**（不是通用 AI 集 surge-ai.list）。因此：
  · **保留 IP-CIDR / IP-CIDR6 / IP-ASN**（Anthropic 自有基础设施 AS399358，随区域扩张更新）；
    输出时 IP 规则一律补 `no-resolve`（防 DNS 泄露面）。
  · **不含 PROCESS-NAME**（Egern 无进程规则类型；为四端通用，进程匹配不写入规则包——Surge Mac 改由域名/IP 命中，损失可忽略）。
  · **不套用 AI 黑名单**：stripe / sentry / segment / intercom / persona / yoti / hcaptcha /
    recaptcha / datadog 等是 Claude 登录、支付、风控、遥测的真实依赖，必须收进来。
    代价（已知并接受）：这些是广域第三方，会把全站同源流量一并导向 Claude 组。
  · 只读 claude_sources/ 本地快照、不联网（与 regen 离线构建纪律一致）。

归并纪律（纯去冗余、不改落点）：
  · (type,value) 去重；
  · DOMAIN 被「同值或父域」DOMAIN-SUFFIX 覆盖者删；
  · KEYWORD 与同值 SUFFIX 并存时删 KEYWORD。

用法（仓库根目录）：
    python skill/scripts/build_claude.py
    python skill/scripts/build_claude.py --src-dir claude_sources --out claude-anthropic.list
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import defaultdict
from pathlib import Path

for _s in ("stdout", "stderr"):
    _f = getattr(sys, _s, None)
    if _f is not None and hasattr(_f, "reconfigure"):
        try:
            _f.reconfigure(encoding="utf-8", errors="replace")
        except (ValueError, OSError):
            pass

ROOT = Path(__file__).resolve().parents[2]

# (文件名, 来源标签) —— 4 个上游项目、5 份文件（bm7 取 Claude+Anthropic 两份）
SOURCES = [
    ("bm7-Claude.list", "blackmatrix7 Claude"),
    ("bm7-Anthropic.list", "blackmatrix7 Anthropic"),
    ("xiaolai-anthropic.list", "xiaolai/anthropic-claude-surge-rules-set"),
    ("imetn-claude.list", "imetn/SurgeToolkit"),
    ("as9929-claude.list", "AS9929/surge-rules"),
]

OK_TYPES = {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD",
            "IP-CIDR", "IP-CIDR6", "IP-ASN"}
IP_TYPES = {"IP-CIDR", "IP-CIDR6", "IP-ASN"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", default=str(ROOT / "claude_sources"))
    ap.add_argument("--out", default=str(ROOT / "claude-anthropic.list"))
    a = ap.parse_args()
    src_dir, out_path = Path(a.src_dir), Path(a.out)

    rules: dict[tuple[str, str], set[str]] = {}

    def add(t: str, v: str, src: str) -> None:
        t, v = t.strip().upper(), v.strip().rstrip(".")
        if t not in OK_TYPES or not v:
            return
        # 域名类含空格非法；但 PROCESS-NAME（如 "Claude Helper"）合法
        if " " in v and t != "PROCESS-NAME":
            return
        rules.setdefault((t, v), set()).add(src)

    for fname, src in SOURCES:
        p = src_dir / fname
        if not p.is_file():
            print("[跳过] 源缺失:", fname)
            continue
        for raw in p.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw.strip()
            if not line or line[0] in "#;":
                continue
            if line == "payload:":
                continue
            line = __import__("re").sub(r"^-\s*", "", line).strip()
            if not line:
                continue
            if line.startswith("+."):
                add("DOMAIN-SUFFIX", line[2:], src); continue
            if line.startswith("full:"):
                add("DOMAIN", line[5:], src); continue
            if line.startswith("domain:"):
                add("DOMAIN-SUFFIX", line[7:], src); continue
            if line.startswith("keyword:"):
                add("DOMAIN-KEYWORD", line[8:], src); continue
            if "@" in line and " " in line:
                line = line.split("@")[0].strip()
                if not line:
                    continue
            parts = line.split(",")
            if len(parts) == 1:
                add("DOMAIN-SUFFIX", parts[0], src); continue
            t = parts[0].strip().upper()
            if len(parts) >= 2:
                add(t, parts[1], src)

    # 归并：KEYWORD 与同值 SUFFIX 并存 → 删 KEYWORD
    for (t, v) in list(rules):
        if t == "DOMAIN-KEYWORD" and ("DOMAIN-SUFFIX", v) in rules:
            del rules[("DOMAIN-KEYWORD", v)]
    # 归并：DOMAIN 被「同值或父域」SUFFIX 覆盖 → 删 DOMAIN
    suffixes = {v for (t, v) in rules if t == "DOMAIN-SUFFIX"}
    for (t, v) in list(rules):
        if t == "DOMAIN" and (v in suffixes or any(v.endswith("." + s) for s in suffixes)):
            del rules[("DOMAIN", v)]

    def bucket(t: str, v: str) -> str:
        lv = v.lower()
        if t in IP_TYPES:
            return "90 IP/ASN(Anthropic 基础设施)"
        if t == "PROCESS-NAME":
            return "91 进程(Mac)"
        if t == "DOMAIN-KEYWORD":
            return "80 关键词(兜底)"
        first = ("anthropic", "claude", "clau.de", "modelcontextprotocol", "ant.dev", "antspace")
        if any(k in lv for k in first):
            return "00 Claude 首方"
        if any(k in lv for k in ("stripe", "persona", "yoti", "hcaptcha", "recaptcha",
                                 "sentry", "datadog", "segment.io", "intercom", "siftscience",
                                 "growthbook", "usefathom", "statsigapi", "cloudflare")):
            return "10 第三方依赖(登录/支付/风控/遥测)"
        return "70 其他"

    groups: dict[str, list] = defaultdict(list)
    for (t, v), srcs in rules.items():
        groups[bucket(t, v)].append((t, v))

    total = sum(len(x) for x in groups.values())
    out = [
        "# NAME: Claude/Anthropic（vendor 专属整合集 · Surge ruleset）",
        "# 生成: skill/scripts/build_claude.py 从 claude_sources/ 的 5 份上游快照归并重建",
        "#   上游: blackmatrix7 Claude/Anthropic · xiaolai · imetn · AS9929（4 项目 5 文件）",
        f"# 合计: {total} 条 —— 本行为条数唯一真源（自动统计，勿手抄）",
        "#",
        "# 定位: vendor 专属包，**不是**通用零 IP AI 集。故保留 IP-CIDR/IP-ASN（无 PROCESS-NAME，四端通用），",
        "#       且不套用 AI 黑名单（stripe/sentry/persona 等是 Claude 真实依赖）。",
        "# 纪律: IP 规则一律带 no-resolve（防 DNS 泄露）；DOMAIN 被父域 SUFFIX 覆盖者删；",
        "#       KEYWORD 与同值 SUFFIX 并存删 KEYWORD —— 均纯去冗余、不改落点。",
        "#",
    ]
    for b in sorted(groups):
        out.append(f"# ==== {b} ====")
        for t, v in sorted(groups[b], key=lambda x: (x[0], x[1])):
            if t in IP_TYPES:
                # IP 类补 no-resolve
                out.append(f"{t},{v},no-resolve")
            else:
                out.append(f"{t},{v}")
        out.append("")

    out_path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"输出 {out_path}: {total} 条规则")
    return 0


if __name__ == "__main__":
    sys.exit(main())
