#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""冻结 Claude/Anthropic 清单的上游源到 claude_sources/（与 freeze_ai.py 平行、互不干扰）。

与 freeze_ai.py 的分工：那边管 ai_sources/（10 份通用 AI 源，零 IP 纪律）；
本脚本只管 claude_sources/ 这一组 Claude/Anthropic 专属源，供 build_claude.py 离线归并。
两目录各自一份 MANIFEST，freeze_ai.py --check 只扫 ai_sources/，本脚本只扫 claude_sources/。

纪律（与仓内一致）：
  · 任一源抓取失败 ⇒ 整体失败、一个字节都不落盘 ⇒ 不提交半新半旧；
  · 4xx 不重试，其余指数退避 3 次；
  · 内容未变的源沿用上次取用时间 ⇒ 上游零变化那一周 manifest 字节不变。

⚠️ 与 ai_sources 的关键差别：Claude 包**允许 IP-CIDR/IP-ASN/PROCESS-NAME**（Anthropic 自有
   基础设施，需随区域扩张更新），不做零 IP 过滤；也**不套用 AI 黑名单**（stripe/sentry 等
   是 Claude 登录/风控/支付的真实依赖）。这是「vendor 专属包」，不是「通用 AI 零 IP 集」。

用法：
    python skill/scripts/freeze_claude.py            # 抓取并更新快照 + MANIFEST.json
    python skill/scripts/freeze_claude.py --check    # 离线校验（CI 用）
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

for _s in ("stdout", "stderr"):
    _f = getattr(sys, _s, None)
    if _f is not None and hasattr(_f, "reconfigure"):
        try:
            _f.reconfigure(encoding="utf-8", errors="replace")
        except (ValueError, OSError):
            pass

ROOT = Path(__file__).resolve().parents[2]
CL_DIR = ROOT / "claude_sources"
MANIFEST = CL_DIR / "MANIFEST.json"
UA = "Mozilla/5.0 (compatible; rfu-rules-freeze-claude/1.0)"

BM7 = "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Surge/"
SOURCES = [
    ("bm7-Claude.list", BM7 + "Claude/Claude.list", "blackmatrix7 Claude"),
    ("bm7-Anthropic.list", BM7 + "Anthropic/Anthropic.list", "blackmatrix7 Anthropic"),
    ("xiaolai-anthropic.list",
     "https://raw.githubusercontent.com/xiaolai/anthropic-claude-surge-rules-set/main/anthropic.list",
     "xiaolai/anthropic-claude-surge-rules-set · 综合"),
    ("imetn-claude.list",
     "https://raw.githubusercontent.com/imetn/SurgeToolkit/main/Rules/claude.list",
     "imetn/SurgeToolkit · Claude"),
    ("as9929-claude.list",
     "https://raw.githubusercontent.com/AS9929/surge-rules/main/claude.list",
     "AS9929/surge-rules · Claude（自托管生成）"),
]


def norm(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def digest(text: str) -> str:
    return hashlib.sha256(norm(text).encode("utf-8")).hexdigest()


def http_get(url: str, attempts: int = 3) -> str:
    last: Exception = RuntimeError("unreachable")
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = e
            if 400 <= e.code < 500 and e.code != 429:
                raise
            if i < attempts - 1:
                time.sleep(2 ** (i + 1))
        except Exception as e:  # noqa: BLE001
            last = e
            if i < attempts - 1:
                time.sleep(2 ** (i + 1))
    raise last


def load_manifest() -> dict | None:
    if not MANIFEST.is_file():
        return None
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def cmd_check() -> int:
    mf = load_manifest()
    if mf is None:
        print("❌ 缺 claude_sources/MANIFEST.json —— 先跑 python skill/scripts/freeze_claude.py")
        return 2
    bad, seen = [], set()
    for s in mf["sources"]:
        p = CL_DIR / s["path"]
        seen.add(s["path"])
        if not p.is_file():
            bad.append("缺文件 %s" % s["path"])
            continue
        t = norm(p.read_text(encoding="utf-8"))
        if digest(t) != s["sha256"]:
            bad.append("sha256 不符（疑似手改）%s" % s["path"])
        if len(t.encode("utf-8")) != s["bytes"]:
            bad.append("字节数不符 %s" % s["path"])
    for p in sorted(CL_DIR.glob("*.list")):
        if p.name not in seen:
            bad.append("未登记的快照 %s —— 手塞源文件同样判负" % p.name)
    if bad:
        print("❌ Claude 上游快照校验失败：")
        for b in bad:
            print("   ·", b)
        return 1
    print("✅ %d 份 Claude 上游快照与 MANIFEST.json 一致（frozen_at=%s）"
          % (len(mf["sources"]), mf.get("frozen_at", "?")))
    return 0


def cmd_fetch() -> int:
    if not CL_DIR.is_dir():
        print("❌ 缺 claude_sources/ 目录")
        return 2
    old = {s["path"]: s for s in (load_manifest() or {}).get("sources", [])}
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    fetched: dict[str, str] = {}
    failed = []

    for name, url, note in SOURCES:
        try:
            text = norm(http_get(url))
            if not text.strip():
                raise RuntimeError("空响应")
            fetched[name] = text
            print("  ✅ %-24s %6d B / %5d 行  %s" % (name, len(text.encode("utf-8")),
                                                     len(text.splitlines()), note))
        except Exception as e:  # noqa: BLE001
            failed.append((name, url, str(e)[:120]))
            print("  ❌ %-24s %s" % (name, str(e)[:120]))

    if failed:
        print("\n❌ %d 个源抓取失败 —— 一个字节都不落盘，快照保持上次成功状态。" % len(failed))
        for n, u, e in failed:
            print("   · %s  %s  (%s)" % (n, u, e))
        return 1

    entries, changed = [], 0
    for name, url, note in SOURCES:
        text = fetched[name]
        d = digest(text)
        prev = old.get(name, {})
        when = prev.get("fetched_at", now) if prev.get("sha256") == d else now
        if prev.get("sha256") != d:
            changed += 1
        entries.append({
            "path": name, "url": url, "note": note, "sha256": d,
            "bytes": len(text.encode("utf-8")), "lines": len(text.splitlines()),
            "fetched_at": when,
        })

    for name, _, _ in SOURCES:
        (CL_DIR / name).write_text(fetched[name], encoding="utf-8", newline="\n")
    frozen_at = max(e["fetched_at"] for e in entries)
    mf = {
        "frozen_at": frozen_at,
        "policy": "Claude/Anthropic 专属包的 5 份上游快照；由 update-claude.yml 月更刷新，build_claude.py 只读本目录离线归并。"
                  "允许 IP-CIDR/IP-ASN/PROCESS-NAME，且不套用 AI 黑名单（stripe/sentry 等是 Claude 真实依赖）。",
        "sources": entries,
    }
    MANIFEST.write_text(json.dumps(mf, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8", newline="\n")
    print("\n落盘 %d 份快照（%d 份有变化），frozen_at=%s" % (len(entries), changed, frozen_at))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="冻结 Claude 上游源到 claude_sources/")
    ap.add_argument("--check", action="store_true", help="离线校验快照与 manifest")
    a = ap.parse_args()
    return cmd_check() if a.check else cmd_fetch()


if __name__ == "__main__":
    sys.exit(main())
