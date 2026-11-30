# GitHub 各领域 Top Skills × 财务BP

从《GitHub 各领域topSkills 1-9.pdf》的 **9 个领域、90 个热门 Skill** 中，筛出与财务BP **直接相关 / 可能相关 / 潜在相关** 的条目，并按财务BP 的真实交付场景重新组织。

**在线浏览：** https://canghaimansui.github.io/finance-bp-skill-map/

---

## 这份清单解决什么问题

GitHub 的 Skill 榜单是按**通用热度**排的，不是按岗位匹配度排的。
设计类、视频类里有大量 30k+ 的项目，但财务BP 一年也用不到几次；
反过来 `openaccountant/skills` 星数标为「专业财务专项」，却是全场最对口的一个。

所以本表用 **tier（相关性）** 而不是 star 排序：

| Tier | 含义 | 数量 |
|:---:|---|:---:|
| **S** | 直接对口 —— 岗位职责内可直接落地 | 16 |
| **A** | 强潜在 —— 需组合或改造后使用 | 33 |
| **B** | 边缘 / 情景 —— 特定场景才用得上，或仅方法论迁移 | 41 |

## 财务BP 场景地图

| 场景 | 主要用到的 Skill |
|---|---|
| 预算与预测 | `openaccountant/skills`、`Day1Global-Skills`、`investorskills` |
| 经营分析与差异归因 | `duckdb-skills`、`csv-data-summarizer`、`finance-skills` |
| 管理报表与口径治理 | `dbt-agent-skills`、`qmd-skill` |
| 费用与投资回报 | `claude-ads`、`notfair-plugin`、`marketingskills` |
| 定价与毛利 | `Product-Manager-Skills / Market Intelligence`、`competitive-research-snapshot` |
| 立项与投资评估 | `PsChina/deep-research`、`serenity-skill`、`finance-skills` |
| 管理层汇报 | `ppt-master`、`guizang-ppt-skill`、`frontend-slides` |
| 对外沟通与文本 | `humanizer`、`stop-slop`、`no-ai-slop` |

## 建议落地顺序

1. **两周内可验证** — `csv-data-summarizer` 处理业务方发来的脏表 → `duckdb-skills` 跑大明细关联 → `ppt-master` 出经营会材料。
2. **一个季度内做深** — `openaccountant/skills` 对齐 P&L 与预算口径；`dbt-agent-skills` 把指标定义写成可测试的模型；`competitive-research-snapshot` 的 **Fact / Inference / Assumption 三分法** 直接改成立项模板。
3. **按需取用** — `PsChina/deep-research`、`serenity-skill` 用于投委会前夜；`humanizer` / `stop-slop` 用于所有对外文本的最后一公里。

## 关于原 PDF 的链接错误（重要）

原榜单 71 个仓库链接中 **26 个指向不存在的仓库**，绝大多数是作者名写错。
本仓库已全部替换为真实地址，并逐一 HTTP 验证，**75 个链接（含子路径）当前全部返回 200，无重定向**。

主要错误类型：

- **整批错误**：13 个条目挂在 `skills-directory/*` 名下，该组织实际只有 2 个无关仓库。真实仓库分散在个人账号，如 `csv-data-summarizer` 实为 `coffeefuelbump` 名下、`buffett-skills` 实为 `agi-now` 名下。
- **作者名错**：`Anil-matcha/Auto-claude-code-research-in-sleep` → `wanshuiyin/...`；`joelhooks/cheat-on-content` → `XBuilderLAB/...`；`tobi/qmd-skill` → `levineam/...`。
- **仓库已改名**：`calesthio/OpenMontage` → `OpenMontageInc/OpenMontage`；`K-Dense-AI/claude-scientific-skills` → `K-Dense-AI/scientific-agent-skills`。

## 星数口径

页面星数**保留 PDF 原文口径**，未做实时校准。实测原榜单星数普遍低于当前真实值（例如 `ui-ux-pro-max-skill` 标 90.4k、实际约 156k；`emilkowalski/skills` 标 2.6k、实际约 61k），说明该 PDF 并非同一时点快照，仅可作粗略参考。**请勿引用本页星数作为权威数据。**

有 3 条按名称匹配到的仓库星数与原榜差距过大，可能并非同一项目，页面已标注 **「待核实」**：
`Generative-Media-Skills`、`social-media-skills`、`serenity-skill`。

## 本地运行

```bash
python3 build.py     # 由 build.py 中的数据生成 index.html
open index.html      # 直接打开，或起个静态服务器
```

页面为纯静态单文件，零依赖、无外链 CDN。

## 免责声明

个人整理与研究用途，与上述任何仓库作者无隶属关系，不构成对任何项目安全性、可用性或授权条款的背书。
各仓库的开源许可证请在使用前自行核对。
