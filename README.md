# GitHub 各领域 Top Skills × 财务BP

从《GitHub 各领域topSkills 1-9.pdf》的 **9 个领域、90 个热门 Skill** 中，筛出与财务BP **直接相关 / 可能相关 / 潜在相关** 的条目，并按财务BP 的真实交付场景重新组织。

**在线浏览：** https://xixiansheng.github.io/finance-bp-skill-map/

---

## 这份清单解决什么问题

GitHub 的 Skill 榜单是按**通用热度**排的，不是按岗位匹配度排的。
设计类、视频类里有大量 30k+ 的项目，但财务BP 一年也用不到几次；
反过来 `openaccountant/skills` 星数标为"专业财务专项"，却是全场最对口的一个。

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
| 费用与投资回报 | `claude-ads`、`NotFair`、`Marketing Skills — Corey Haines` |
| 定价与毛利 | `Product-Manager-Skills / Market Intelligence`、`Competitive Research Snapshot` |
| 立项与投资评估 | `Deep Research — PsChina`、`serenity-skill`、`Startup Analysis` |
| 管理层汇报 | `PPT Master`、`guizang-ppt-skill`、`frontend-slides` |
| 对外沟通与文本 | `humanizer`、`stop-slop`、`no-ai-slop` |

## 建议落地顺序

1. **两周内可验证** — `csv-data-summarizer` 处理业务方发来的脏表 → `duckdb-skills` 跑大明细关联 → `PPT Master` 出经营会材料。
2. **一个季度内做深** — `openaccountant/skills` 对齐 P&L 与预算口径；`dbt-agent-skills` 把指标定义写成可测试的模型；`Competitive Research Snapshot` 的 **Fact / Inference / Assumption 三分法** 直接改成立项模板。
3. **按需取用** — `serenity-skill`、`Deep Research — PsChina` 用于投委会前夜；`humanizer` / `stop-slop` 用于所有对外文本的最后一公里。

## 已知的数据问题（原文如此，未作修改）

- 第 02 类中 `claude-scientific-skills` 与 `scientific-agent-skills` 指向**同一仓库**，疑为原文重复收录。
- `Marketing Skills — Corey Haines` 与 `marketingskills` 链接相同，同样为重复条目。
- 第 04 类标题为「Excel / 数据分析」，但入选条目几乎全是金融与交易类，真正处理数据的 Skill（duckdb、dbt、csv）反而排在末位。

## 本地运行

```bash
python3 build.py     # 由 build.py 中的数据生成 index.html
open index.html     # 直接打开，或起个静态服务器
```

页面为纯静态单文件，零依赖、无外链 CDN，直接用浏览器打开即可预览；GitHub Pages 亦直接托管根目录。

## 免责声明

个人整理与研究用途，与上述任何仓库作者无隶属关系，不构成对任何项目安全性、可用性或授权条款的背书。
各仓库的开源许可证请在使用前自行核对；星数为 PDF 快照时点数据，可能已变化。
