<div align="center">

<img src="icons/Surge.png" height="56" alt="Surge">&nbsp;&nbsp;&nbsp;<img src="icons/Egern.png" height="56" alt="Egern">&nbsp;&nbsp;&nbsp;<img src="icons/mihomo.png" height="56" alt="mihomo">&nbsp;&nbsp;&nbsp;<img src="icons/sing-box.svg" height="56" alt="sing-box">

# 🛑 RFU 去广告规则

拦得准 · 放得对 · 负担轻

[![Ads](https://img.shields.io/badge/%E6%8B%A6%E6%88%AA-9014%20%E6%9D%A1-0969da?style=flat-square)](#-拿来即用)
[![White](https://img.shields.io/badge/%E6%94%BE%E8%A1%8C-50%20%E6%9D%A1-2da44e?style=flat-square)](#-拿来即用)
[![Frozen](https://img.shields.io/badge/Frozen-Jinx%203.2.3-8250df?style=flat-square)](https://github.com/VME98/jinx-rules)
[![CI](https://github.com/RiverFlowsInUUU/RFU-Rules/actions/workflows/ci.yml/badge.svg)](https://github.com/RiverFlowsInUUU/RFU-Rules/actions/workflows/ci.yml)

[![mihomo](https://img.shields.io/badge/mihomo-OpenClash-1f6feb?style=flat-square)](#-拿来即用)
[![Surge](https://img.shields.io/badge/Surge-RULE--SET-orange?style=flat-square)](#-拿来即用)
[![Egern](https://img.shields.io/badge/Egern-%E5%A4%8D%E7%94%A8%20Surge%20%E6%A0%BC%E5%BC%8F-8957e5?style=flat-square)](#-拿来即用)
[![sing-box](https://img.shields.io/badge/sing--box-source%20JSON-blue?style=flat-square)](#-拿来即用)

</div>

> 🤖 AI agent 维护入口 → [`skill/SKILL.md`](skill/SKILL.md)

一份域名名单，四个代理内核 —— **mihomo · Surge · Egern · sing-box**。

换客户端，不必换名单。**拦的相同。放的相同。误杀的救法也相同 —— 49 条放行，一处维护。**
不同的只是格式 —— 那是我们的事，不是你的事。

## 📥 拿来即用

| <div align="center">客户端</div> | <div align="center">🚫 拦截规则集</div> | <div align="center">✅ 放行规则集</div> |
|:--|:--|:--|
| **mihomo** / OpenClash | [`mihomo-ads.yaml`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ads.yaml) `9014` | [`mihomo-direct.yaml`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-direct.yaml) `50` |
| **mihomo**（`domain` 行为 · 可选） | [`mihomo-ads-domain.yaml`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ads-domain.yaml) · [`mihomo-ads-domain.mrs`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ads-domain.mrs) | [`mihomo-direct-domain.yaml`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-direct-domain.yaml) · [`mihomo-direct-domain.mrs`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-direct-domain.mrs) |
| **Surge** / **Egern** | [`surge-ads.list`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-ads.list) `9014` | [`surge-direct.list`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-direct.list) `50` |
| **sing-box** | [`sing-box-ads.json`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/sing-box-ads.json) `9014` | [`sing-box-direct.json`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/sing-box-direct.json) `50` |

链接即地址。备用镜像换前缀：`https://cdn.jsdelivr.net/gh/RiverFlowsInUUU/RFU-Rules@main/`。

<details>
<summary>🤖 还有一份 <b>RFU-AI</b> 分流清单（AI 策略组用）</summary>

它和上面两组不是一回事：既不拦截也不放行，而是把 AI 服务域名送进 `AI` 组。由 10 份上游快照归并而来，随每周上游刷新重建；条数会变，以文件头注为准，此处不写死。

| 客户端 | 规则集 |
|:--|:--|
| **mihomo** / OpenClash | [`mihomo-ai.yaml`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ai.yaml) |
| **Surge** / **Egern** | [`surge-ai.list`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-ai.list) |

> [!IMPORTANT]
> mihomo 侧必须声明 `behavior: classical`、`format: yaml`。这份清单含 `DOMAIN-KEYWORD` 与 `URL-REGEX`，`domain` 行为下它们就是一串永远匹配不上的字符。
>
> `googleapis.com` 宽后缀被刻意收窄（YouTube 误伤实测）、`-pa` 动态命名空间由一条 `DOMAIN-KEYWORD` 兜住 —— 这些人工裁定写在 `skill/scripts/build_ai.py` 的常量里，上游快照刷新不会把它们冲掉。生成链与独立闸门见 `skill/SKILL.md`。

</details>

<details>
<summary>🍂 想再叠加 <b>AWAvenue</b>？（可选 —— 969 条已含 912）</summary>

| <div align="center">客户端</div> | <div align="center">🚫 拦截规则集</div> |
|:--|:--|
| **mihomo** / OpenClash | [`AWAvenue-Ads-Rule-Clash-Classical.yaml`](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/Filters/AWAvenue-Ads-Rule-Clash-Classical.yaml) `965` |
| **Surge** | [`AWAvenue-Ads-Rule-Surge-RULE-SET.list`](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/Filters/AWAvenue-Ads-Rule-Surge-RULE-SET.list) `965` |
| **sing-box** | [`AWAvenue-Ads-Rule-Singbox.json`](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/Filters/AWAvenue-Ads-Rule-Singbox.json) `965` |

重复规则对结果无副作用。第三方规则由对方托管，只给官方地址。

</details>

## 🚦 拦得准 · 放得对

只记一条：**放行在前，拦截在后，其余分流接在后面。**

```text
1. 放行 → DIRECT   ← 49 条功能域，推送与登录全靠它
2. 拦截 → REJECT   ← 9014 条，四类域名
3. 其余分流        ← 照你原有的走
```

> [!IMPORTANT]
> 拦截集收了 `umeng.com`、`tanx.com` 这类平台主域，放行清单保的是同族里的功能子域 —— 更具体的先命中，各得其所。**删掉放行行，推送和微信登录立刻失效。** 重叠当前是 **42 条**，逐条列在 [`OVERLAP.md`](OVERLAP.md)。

> [!WARNING]
> Surge 拦截行**不要加 `pre-matching`** —— 它抢先于一切规则生效，放行清单整份作废。用 `extended-matching` 即可。

<details>
<summary>🔷 <b>mihomo / OpenClash</b></summary>

```yaml
rule-providers:
  rfu-ads:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ads.yaml"
    path: ./rule_provider/rfu-ads.yaml
    interval: 604800
  rfu-direct:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-direct.yaml"
    path: ./rule_provider/rfu-direct.yaml
    interval: 604800

rules:
  - RULE-SET,rfu-direct,DIRECT
  - RULE-SET,rfu-ads,REJECT
```

> [!IMPORTANT]
> OpenClash 需关闭 `绕过中国大陆 IP`（`china_ip_route`）：大陆 IP 直接放行、不进内核，规则会整体失效。

```bash
uci set openclash.config.china_ip_route='0' && uci commit openclash
/etc/init.d/openclash restart
```

</details>

<details>
<summary>🔷 <b>mihomo / OpenClash</b>（第二种形态：<code>domain</code> 行为 · <code>mrs</code>）</summary>

同一份名单、换匹配算法：`behavior: classical` 把 payload 逐条解析成规则、匹配时**线性遍历**；
`behavior: domain` 在加载时建前缀树，匹配是按标签下沉的一次查表。命中结果完全一致，
差别只在每连接的成本 —— 前者最坏要走满 8638 次比较，后者是几次查表。ARM 四核 / 1GB 内存
这一档的软路由能看出 CPU 曲线差别，强机上看不出。

```yaml
rule-providers:
  rfu-ads-domain:
    type: http
    behavior: domain
    format: mrs      # 也可用 yaml；mrs 体积更小、加载更快，需要 mihomo v1.18.7+
    url: "https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ads-domain.mrs"
    path: ./rule_provider/rfu-ads-domain.mrs
    interval: 604800
```

- 条目数与 [`mihomo-ads.yaml`](https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/mihomo-ads.yaml) **逐条等价**，是同一名单的两种序列化。可读的那份是 `mihomo-ads-domain.yaml`，紧凑的那份是 `.mrs`；选其一即可。
- `mihomo-direct.yaml` 没有对应形态 —— 50 条精确放行换算法没有收益，而它是「更具体的先命中」这条顺序保护的承载者，动它风险大于收益。
- **老地址不变**：`mihomo-ads.yaml` 仍是默认，classical 行为照旧可用。

> [!NOTE]
> 上面那条 IMPORTANT 说的是**规则层**拦截的前提 —— 大陆 IP 不进内核，`RULE-SET,rfu-ads,REJECT` 就轮不到评估。mihomo 还能把拦截放到 **DNS 应答层**，那一层不受绕行影响：

```yaml
dns:
  fake-ip-filter:
    - "rule-set:rfu-ads"                  # 广告域名不返回 fake-ip
  nameserver-policy:
    "rule-set:rfu-ads": rcode://success   # 直接回空回答（NOERROR、无记录）
    "rule-set:private,cn": *doh_cn        # ← 必须排在广告那条之后
```

`rcode://success` 在 DNS 应答阶段就把域名拒掉 —— 客户端拿不到地址、连不上，与「流量进不进内核」无关。所以「开绕过大陆 + 保留去广告」是成立的，前提是拦截写在 DNS 层而不是规则层。

⚠️ `nameserver-policy` 是**顺序匹配**，广告那条必须排在 `cn` 兜底之前。顺序颠倒后大陆广告域名会先被 `cn` 解析掉，现象与「广告突然变多」一模一样，很难归因。

</details>

```
[Rule]
RULE-SET,https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-direct.list,DIRECT,extended-matching
RULE-SET,https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-ads.list,REJECT,extended-matching
```

`extended-matching` 让域名规则在 App 直连 IP 时按 TLS SNI / HTTP Host 兜底，缺了它拦截会大批失效。

</details>

<details>
<summary>🟣 <b>Egern</b>（直接复用 Surge 那份）</summary>

```yaml
rules:
- rule_set:
    name: RFU-Direct
    match: https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-direct.list
    policy: DIRECT
    update_interval: 604800
- rule_set:
    name: RFU-Ads
    match: https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/surge-ads.list
    policy: AD
    update_interval: 604800
```

DNS 层拒答（可选）与组名改法见[详情](DetailsReadme/DetailsReadme.md)。

</details>

<details>
<summary>🔷 <b>sing-box</b>（1.14.2 实测）</summary>

```json
{
  "route": {
    "rule_set": [
      { "type": "remote", "tag": "rfu-direct", "format": "source",
        "url": "https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/sing-box-direct.json",
        "update_interval": "7d" },
      { "type": "remote", "tag": "rfu-ads", "format": "source",
        "url": "https://raw.githubusercontent.com/RiverFlowsInUUU/RFU-Rules/main/sing-box-ads.json",
        "update_interval": "7d" }
    ],
    "rules": [
      { "rule_set": ["rfu-direct"], "outbound": "direct" },
      { "rule_set": ["rfu-ads"], "action": "reject" }
    ]
  }
}
```

</details>

## 🧾 一目了然

| | | |
|:--|:--|:--|
| 🚫 拦截 | **9014 条** | 广告 · 统计 · 隐私采集（含设备遥测） · PCDN；灰产在构建时就被排除 |
| ✅ 放行 | **50 条** | 43 条精确 + 7 条后缀（含 6 条手工补充） |
| 🧩 同源 | 四端逐条等价 | 换客户端不换名单 |
| ⚡ 双形态 | `classical` / `domain` | mihomo 多一种匹配算法可选：同一名单、逐条等价，只是查询从线性扫变成前缀树 |
| 🪶 轻量 | 纯域名后缀 | 无通配 · 无正则 · 无 IP，软路由与手机都跑得动 |
| 📌 上游快照 | jinx 钉死 `3.2.3` · 其余每周刷新 | 构建只读快照，定时工作流自动更新 |

## 📖 按需查阅

| 文档 | 内容 |
|:--|:--|
| 📘 [`DetailsReadme`](DetailsReadme/DetailsReadme.md) | 数据从哪来 · 为何这么取舍 · 转换原理 · 一致性保证 |
| 🧪 [`skill/SKILL.md`](skill/SKILL.md) | 构建链 · 断言口径 · 加新源流程 |
| 🔨 想本地构建？ | `bash skill/scripts/regen.sh` —— 一条命令重跑全部产物（含 AI 两份、mihomo domain 形态两份）+ 三层闸门（Windows 需 Git Bash 或 WSL） |
| 🧷 [`OVERLAP.md`](OVERLAP.md) · [`WHITELIST-SLIM.md`](WHITELIST-SLIM.md) | 重叠清单 · 瘦身留痕（构建生成，CI 校验） |
| 📄 [`NOTICE.md`](NOTICE.md) | 来源与使用条件（数据 vs 脚本分开授权） |
| 📅 [`CHANGELOG.md`](CHANGELOG.md) | 变动记录 |

## 📚 来源

本仓站在八个上游的肩上，名单如下 —— 各归其位，皆可溯源：

| 来源 | 本仓取用 |
|:--|:--|
| [VME98/jinx-rules](https://github.com/VME98/jinx-rules) | 基线主源 · 黑白名单明文 · 数据 `3.2.3`（2026-10-18 冻结） |
| [217heidai/adblockfilters](https://github.com/217heidai/adblockfilters) | 聚合规则站 · lite 档与 china 直连清单 |
| [TG-Twilight/AWAvenue-Ads-Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | 秋风规则 · 国内 App 广告 |
| [AdguardTeam/AdguardFilters](https://github.com/AdguardTeam/AdguardFilters) | AdGuard 中文过滤器 |
| [cjx82630/cjxlist](https://github.com/cjx82630/cjxlist) | CJX's Annoyance List · 中文骚扰补充 |
| [xinggsf/Adblock-Plus-Rule](https://github.com/xinggsf/Adblock-Plus-Rule) | 视频广告规则 |
| [damengzhu/banad](https://github.com/damengzhu/banad) | jiekouAD · 接口广告收集 |
| [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | 设备遥测切片 · `native.{xiaomi,oppo-realme,vivo,huawei}` ∩ 其 Normal 基线 · **一次性导入 `363` 条**（2026-11-07），不跟随更新 · GPL-3.0 |

前七个源的快照全部落盘在 `upstream/`，构建不联网；hagezi 的那 363 条是一次性人工导入，直接写在
[`custom-ads.list`](custom-ads.list)，不占快照、不进周更。数据版权归各上游，本仓不主张；
任一上游作者有异议，开 issue 即下架对应来源。

---

<div align="center">

🛑 拦得准 · 放得对 · 负担轻

</div>
