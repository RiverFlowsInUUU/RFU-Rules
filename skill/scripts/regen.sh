#!/usr/bin/env bash
# regen.sh —— 一条命令重跑全部八份产物（离线，只读仓内快照）
#
# 顺序不可交换：
#   ① direct 先生成 —— build_ads.py 要读 surge-direct.list 做「顺序保护重叠」报告；
#   ② ads 再由三支路合成 —— 只读 upstream/，不联网；
#   ③ AI 清单由 ai_sources/ 的 10 份快照单独归并（含 DOMAIN-KEYWORD / URL-REGEX，
#      不能走 convert_ruleset.py 的 exact/suffix 两支路）；
#   ④ 闸门最后跑：verify_products 判 ads/direct、verify_ai 判 AI、selftest 证明
#      闸门本身能抓错。本脚本全程不联网；抓上游是 update.yml 里 freeze_*.py 的活。
#
# 用法：
#   bash skill/scripts/regen.sh            # 重跑 + 校验
#   bash skill/scripts/regen.sh --build    # 只重跑，不校验
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

PY="${PYTHON:-python3}"
command -v "$PY" >/dev/null 2>&1 || PY=python

SK=skill/scripts/convert_ruleset.py

echo "== 0/4 校验上游快照未被手改 =="
"$PY" skill/scripts/freeze_upstream.py --check
"$PY" skill/scripts/freeze_ai.py --check

echo
echo "== 1/4 direct 放行清单（上游白名单 → 瘦身 → 三平台）=="
"$PY" "$SK" --src upstream/jinx-3.2.3 --out . \
    --fixed whitelist.txt --wild whitelist_wildcard.txt \
    --tag direct --mode exact --naming repo \
    --guard-against-fixed blacklist.txt \
    --guard-against-wild blacklist_wildcard.txt \
    --slim-report WHITELIST-SLIM.md \
    --extra-white custom-direct.list \
    --mihomo-domain

echo
echo "== 2/4 ads 域名集（三支路合成）+ 重叠清单 =="
# --overlap 让「白名单×拦截集」的重叠清单落盘成仓库根的 OVERLAP.md。
# 此前它只在 build/ 里（被 gitignore），订阅者看不到、CI 也不校验 ——
# 而它恰恰是本仓最该被看见的风险（42 条域名只能靠规则顺序存活）。
"$PY" skill/scripts/build_ads.py --overlap OVERLAP.md

echo
echo "== 3/4 ads 产物（→ mihomo classical / mihomo domain+mrs / Surge / sing-box）=="
# --label 决定产物表头 `# source:` 的文案。别让内部中间目录（build/ads）
# 出现在用户会下载的文件里 —— 那对读者毫无意义。
# --mihomo-domain 额外产两份 mihomo domain 形态（同一个名单换匹配算法：前缀树
# 查表而非线性遍历），给要压匹配开销的 mihomo/OpenClash 用户；classical 那份
# 仍是默认地址、不动，所以对现有订阅者零影响。
"$PY" "$SK" --src build/ads --out . \
    --fixed ads-src.txt \
    --tag ads --mode suffix --naming repo \
    --label "$(cat build/ads/label.txt)" \
    --extra custom-ads.list \
    --mihomo-domain

echo
echo "== 3.5/4 文档读数同步（构建器管产物，本步管读数，闸门随后独立复核）=="
# 周更自动化的一半（v10 审查缺陷 2）：上游条目变化 → 产物条数变化 →
# README/SKILL/Details 的手写读数若不同步，第 5 段必判负，有 diff 也提交不出去。
# verify 不读本脚本的输出、只对文件实际，同步错了照样红 —— 不构成同构互保。
"$PY" skill/scripts/sync_doc_counts.py

echo
echo "== 3.6/4 RFU-AI 清单（ai_sources/ 10 源归并 → mihomo / Surge 两格式）=="
"$PY" skill/scripts/build_ai.py > /dev/null
"$PY" skill/scripts/to_mihomo_ai.py

echo
if [ "${1:-}" = "--build" ]; then
  echo "== 只构建，跳过校验 =="
  echo "⚠️ 本次产物未经三层闸门校验 —— 提交前请补跑 bash skill/scripts/regen.sh（不带 --build）"
  exit 0
fi

echo "== 4/4 闸门（三层）=="
"$PY" skill/tests/verify_products.py
"$PY" skill/tests/verify_ai.py
"$PY" skill/tests/selftest_negative.py

echo
echo "✅ 全部通过。产物：mihomo-ads.yaml / surge-ads.list / sing-box-ads.json"
echo "                  mihomo-ads-domain.{yaml,mrs} + mihomo-direct-domain.{yaml,mrs}（domain 行为，可选）"
echo "                  mihomo-direct.yaml / surge-direct.list / sing-box-direct.json"
echo "                  mihomo-ai.yaml / surge-ai.list（Egern 复用 Surge 格式；AI 含 KEYWORD/REGEX，只能 classical）"
