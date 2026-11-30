# -*- coding: utf-8 -*-
"""
生成《GitHub 各领域 Top Skills × 财务BP》静态站点。
数据源：GitHub 各领域topSkills 1-9.pdf（2025 年快照，星数为 PDF 原文口径）
"""
import json, html, pathlib

# tier: S=直接对口  A=强潜在  B=边缘/情景适用
# cat:  PDF 中的 01-09 领域编号
S, A, B = "S", "A", "B"

RAW = [
 # ---------------- 01 PPT / 演示文稿 ----------------
 ("01","PPT Master","55.0k","hugohe3/ppt-master","https://github.com/hugohe3/ppt-master",
  "原生 PPTX 路线，直接生成真正可编辑的 PowerPoint，支持原生形状、图表、模板、转场与动画。",S,
  "月度经营分析会、预算评审会、董事会材料的正式 PPTX 产出。原生形状意味着财务同事可以继续改数、改批注，不会被锁死在图片里。",
  ["经营分析会 deck","预算评审材料","董事会/管理层汇报"]),
 ("01","frontend-slides","29.4k","zarazhangrui/frontend-slides","https://github.com/zarazhangrui/frontend-slides",
  "动画丰富的 HTML 演示文稿 Skill，偏高审美、网页原生和强视觉表达。",A,
  "数据看板型的内部汇报：HTML 可直接嵌图表、可部署到内网，适合每周经营例会这类高频、需要滚动更新的材料。",
  ["周度经营例会","指标看板型汇报"]),
 ("01","guizang-ppt-skill","26.5k","op7418/guizang-ppt-skill","https://github.com/op7418/guizang-ppt-skill",
  "电子杂志 × 瑞士国际主义视觉系统，适合中文叙事、观点和分析型 Deck。",A,
  "中文语境下的“观点型”汇报最吃排版：预算答辩、费用管控方案、组织降本提案，需要把结论讲清楚而不是堆表格。",
  ["预算答辩","降本方案汇报","专题分析报告"]),
 ("01","huashu-design","24.2k","alchaincyf/huashu-design","https://github.com/alchaincyf/huashu-design",
  "更宽泛的设计 Skill，但包含高质量 Slides、动效、视觉评审与 MP4 输出。",A,
  "附带“视觉评审”环节，可在出稿前自查排版问题，减少财务材料反复被退回改格式的返工。",
  ["汇报材料视觉质检","培训课件"]),
 ("01","Banana Slides","15k+","Anionex/banana-slides","https://github.com/Anionex/banana-slides",
  "一站式 AI PPT 生成，从一句话、大纲或模板生成，并支持导出可编辑 PPTX。",A,
  "把经营分析结论先写成大纲，再快速铺成初稿，适合“明天就要一版”的应急场景。",
  ["快速初稿","数据快报"]),
 ("01","dashi-ppt-skill","8.4k","chuspeeism/dashi-ppt-skill","https://github.com/chuspeeism/dashi-ppt-skill",
  "浏览器可编辑演示文稿，多主题生成，并可导出 HTML、PDF、PPTX。",A,
  "一次生成、三种格式分发：PDF 给外部、PPTX 给内部改、HTML 上内网。适合季度经营回顾的多渠道分发。",
  ["多格式分发","季度回顾"]),
 ("01","html-ppt-skill","5.9k","lewislulu/html-ppt-skill","https://github.com/lewislulu/html-ppt-skill",
  "HTML PPT Studio：24 个主题、31 种布局、20+ 动效。",B,
  "布局库够多，适合做固定的“月报模板”，把 31 种布局沉淀成部门标准版式。",
  ["月报模板标准化"]),
 ("01","codex-ppt-skill","2.1k","harish-garg/codex-ppt-skill","https://github.com/ningzimu/codex-ppt-skill",
  "面向 Codex 的 HTML presentation deck / slide-style visual document Skill。",B,
  "偏“文档式幻灯片”，适合把一份分析报告直接排版成一页页的视觉文档。",
  ["分析报告视觉化"]),
 ("01","ppt-image-first","1.2k","liyupi/ppt-image-first","https://github.com/NyxTides/ppt-image-first",
  "Image-first PPT 工作流，强调先做视觉资产再组装演示文稿。",B,
  "先定视觉资产再拼页面，适合品牌宣传、对外招商类材料，不太适合数字密集的财务汇报。",
  ["对外招商材料"]),
 ("01","PPT-Design-Skill","1.2k","skills-directory/PPT-Design-Skill","https://github.com/sunchaokun/PPT-Design-Skill",
  "强调海量风格、布局控制、AI 图片生成和可编辑 PPTX 输出。",A,
  "风格库大，适合为不同业务线做差异化版式（To B 业务 vs 零售业务 的汇报风格本就不同）。",
  ["多业务线版式","可编辑 PPTX"]),

 # ---------------- 02 研报 / 深度研究 ----------------
 ("02","last30days-skill","39.6k","mvanhorn/last30days-skill","https://github.com/mvanhorn/last30days-skill",
  "从 Reddit、X 等近期讨论做研究，再把真实讨论综合成可用结论和 Prompt。",A,
  "做收入端判断时，需要“最近 30 天市场在聊什么”。可作为行业景气度、客户情绪的快速前置侦察。",
  ["行业景气快照","客户情绪侦察"]),
 ("02","academic-research-skills","30.2k","ai-research-skills/academic-research-skills","https://github.com/Imbad0202/academic-research-skills",
  "完整学术研究链：research → write → review → revise → finalize。",A,
  "研究链条完整且自带 review/revise 环节，适合新业务可行性研究这种“结论要经得起追问”的长周期任务。",
  ["新业务可行性研究","行业深度报告"]),
 ("02","claude-scientific-skills","28k","K-Dense-AI/claude-scientific-skills","https://github.com/K-Dense-AI/scientific-agent-skills",
  "面向科研、分析和科学写作的大型 Claude Skills 集合。",B,
  "偏科研口径，财务BP 一般用不上，除非涉及研发费用资本化、专利估值等交叉场景。",
  ["研发费用分析（交叉）"]),
 ("02","scientific-agent-skills","28k","K-Dense-AI/claude-scientific-skills","https://github.com/K-Dense-AI/scientific-agent-skills",
  "研究、科学、工程、分析、金融和写作的一体化 Agent Skills。",A,
  "PDF 原文此处与上一条指向同一仓库，疑为原文重复/笔误，建议以仓库实际目录为准。其“金融+分析”模块对财务BP 有交叉价值。",
  ["跨领域分析","金融模块"]),
 ("02","humanizer","23.7k","blader/humanizer","https://github.com/blader/humanizer",
  "把 AI 味明显的文字改得更自然，适合文章和报告最后一轮润色。",S,
  "财务BP 的报告最怕“正确的废话”。用于分析结论、邮件、说明性文字的最后一轮润色，几乎零成本、见效快。",
  ["分析结论润色","邮件/说明文","汇报讲稿"]),
 ("02","Auto-claude-code-research-in-sleep","11.9k","Anil-matcha/Auto-claude-code-research-in-sleep","https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep",
  "轻量 Markdown-only 的自动研究工作流，适合持续迭代式研究。",A,
  "Markdown-only 意味着产物可进 Git、可版本化。适合把“行业月度跟踪”做成每月自动跑一次的沉淀型资产。",
  ["行业月度跟踪","持续研究迭代"]),
 ("02","stop-slop","10k","hardikpandya/stop-slop","https://github.com/hardikpandya/stop-slop",
  "专门清除 AI 写作痕迹和套路化表达。",S,
  "与 humanizer 互补：一个去套话，一个增自然度。用于预算说明、制度文件这类“必须像人写的”正式文本。",
  ["制度/说明文件","正式对外文本"]),
 ("02","AI-research-SKILLs","9.6k","Orchestra-Research/AI-research-SKILLs","https://github.com/Orchestra-Research/AI-research-SKILLs",
  "面向 AI 研究与工程的开源 Skills 库，适合技术研报和研究工作流。",B,
  "偏技术研究。若所在行业是 AI/软件，可用于理解被投企业或竞品的技术路线。",
  ["技术型标的尽调"]),
 ("02","Research Writing Skill","3.2k","Norman-bury/research-writing-skill","https://github.com/Norman-bury/research-writing-skill",
  "偏正式科研与长文写作，覆盖选题、文献综述、证据驱动写作、图表和 LaTeX 成稿。",A,
  "“证据驱动写作”这一条很关键——财务结论必须能追溯到数据。其结构化引用习惯可迁移到经营分析报告。",
  ["证据链式报告","长篇分析"]),
 ("02","Deep Research — Weizhena","876","Weizhena/Deep-Research-skills","https://github.com/Weizhena/Deep-Research-skills",
  "先生成研究大纲，再逐项深挖并汇总成结构化报告，适合市场、技术与学术调研。",A,
  "先大纲后深挖，天然贴合“投资立项报告”的章节结构：市场—竞争—模式—财务—风险。",
  ["立项报告","市场调研"]),
 ("02","Deep Research — PsChina","<1k","PsChina/deep-research","https://github.com/PsChina/deep-research",
  "多步深度研究：研究计划、多源验证、反方证据、交叉核实，最后输出顾问级报告。",S,
  "“反方证据”是财务BP 最缺的一环——业务提报的方案往往只有正面论证。用它强制做反面压力测试，再进投委会。",
  ["立项反方论证","投委会材料","资本开支评审"]),
 ("02","Deep Research — hint-shu","<1k","hint-shu/deep-research","https://github.com/hint-shu/deep-research",
  "把研究分成 L0–L5 六档，从快速事实核查到长时深度研究，可按任务控制研究强度。",A,
  "分级研究强度=分级投入成本。日常比价用 L1，重大投资用 L5，避免用牛刀杀鸡。",
  ["研究强度分级","成本可控调研"]),

 # ---------------- 03 市场营销 / 广告 ----------------
 ("03","Marketing Skills — Corey Haines","50.5k","coreyhaines31/marketingskills","https://github.com/coreyhaines31/marketingskills",
  "完整 AI 营销技能库，覆盖 CRO、文案、SEO、Analytics、增长与营销工程。",A,
  "其 Analytics / CRO 模块可用于营销费用 ROI、渠道转化效率分析——这是财务BP 审核市场预算时最需要的数据语言。",
  ["营销费用 ROI","渠道效率分析"]),
 ("03","marketingskills","32.9k","coreyhaines31/marketingskills","https://github.com/coreyhaines31/marketingskills",
  "目前头部营销 Skills：CRO、文案、SEO、Analytics、增长工程与 GTM。",A,
  "与上条同一仓库（PDF 中重复收录）。GTM 模块可用于新品上市的费用测算与回收期假设。",
  ["新品上市测算","GTM 费用"]),
 ("03","Claude Skills — Alireza Rezvani","26.1k","alirezarezvani/claude-skills","https://github.com/alirezarezvani/claude-skills",
  "大型专业 Skills 库，其中营销模块覆盖内容、SEO/AEO、CRO、渠道、增长与营销运营。",A,
  "大而全的综合库，真正的价值是“营销运营”模块——预算分配、渠道组合，可与费用分析对接。",
  ["预算分配","渠道组合"]),
 ("03","claude-seo","8.7k","AgriciDaniel/claude-seo","https://github.com/AgriciDaniel/claude-seo",
  "通用 SEO Skill，可对网站和业务做系统 SEO 分析。",B,
  "SEO 本身不产生直接财务动作，但其“投入—流量—转化”的拆解框架可用于数字营销费用归因。",
  ["数字营销归因"]),
 ("03","geo-seo-claude","8.1k","eyaltoledano/geo-seo-claude","https://github.com/zubair-trabzada/geo-seo-claude",
  "GEO / AI 搜索优化：可引用性、AI crawler、品牌权威、Schema 和平台优化。",B,
  "新兴预算科目（AI 搜索优化）的评估框架。若公司开始投这类费用，可用它判断钱花得是否有依据。",
  ["新兴营销科目评估"]),
 ("03","claude-ads","5.9k","AgriciDaniel/claude-ads","https://github.com/AgriciDaniel/claude-ads",
  "付费广告审计与优化 Skill，偏 Google/Meta 等广告分析。",S,
  "付费投放是典型“花得快、说不清”的费用。用它做广告账户审计，直接输出可对账的浪费点，是财务BP 介入市场费用的抓手。",
  ["广告费审计","投放浪费识别","市场费用稽核"]),
 ("03","cheat-on-content","3.9k","joelhooks/cheat-on-content","https://github.com/XBuilderLAB/cheat-on-content",
  "把每一条内容当成可校准的增长实验，适合内容营销。",A,
  "“可校准的实验”思路可直接迁移到费用测试：小预算 A/B 投放→验证假设→再放量，替代一次性大额投放。",
  ["小步投放测试","预算放量决策"]),
 ("03","NotFair","2.8k","NotFairAI/NotFair","https://github.com/nowork-studio/notfair-plugin",
  "SEO、GEO、Google Ads、Meta Ads 的开源 Claude Skills。",A,
  "覆盖多渠道广告，适合做跨平台投放的费用效率横向对比（同一笔预算在不同平台的边际产出）。",
  ["跨平台投放对比"]),
 ("03","aaron-marketing-skills","2.3k","aaron-he-zhu/aaron-marketing-skills","https://github.com/aaron-he-zhu/aaron-marketing-skills",
  "SEO、GEO、Creator Marketing、内容优化与 Campaign 框架。",B,
  "Campaign 框架可用于“一次活动花了多少、带来多少”的事后复盘模板。",
  ["活动费用复盘"]),
 ("03","seo-geo-claude-skills","2.1k","skills-directory/seo-geo-claude-skills","https://github.com/aaron-he-zhu/seo-geo-claude-skills",
  "20 个 SEO/GEO Skills，覆盖关键词、内容、技术审计和排名追踪。",B,
  "排名追踪可做长期趋势，但对财务BP 属边缘，除非负责整个市场部的 BP。",
  ["市场部 BP（边缘）"]),

 # ---------------- 04 Excel / 数据分析 ----------------
 ("04","finance-skills","3.3k","himself65/finance-skills","https://github.com/himself65/finance-skills",
  "虽偏金融，但是真实高热的数据分析 Skill 集合：市场数据、分析、交易与报告。",S,
  "被同时收录在 04 与 08 两个领域，说明它是“数据分析×金融”的交叉头部。其结构化数据分析与报告生成流程可直接用于经营分析。",
  ["经营数据分析","财务报告生成"]),
 ("04","claude-trading-skills","2k","trading-skills/claude-trading-skills","https://github.com/tradermonty/claude-trading-skills",
  "市场分析、策略审查、风险检查与交易研究工作流。",B,
  "交易导向强。可取的是“策略审查+风险检查”的双重校验结构，用于预算假设的压力测试。",
  ["假设压力测试"]),
 ("04","AlphaGBM/skills","1k","AlphaGBM/skills","https://github.com/AlphaGBM/skills",
  "基于真实数据的期权与市场智能 Skills。",B,
  "期权/Greeks 属衍生品范畴。仅当公司有套保、外汇期权业务时才有直接价值。",
  ["外汇/利率套保（情景）"]),
 ("04","Day1Global-Skills","928","Day1Global/Day1Global-Skills","https://github.com/star23/Day1Global-Skills",
  "美股、宏观与加密市场研究 Skills。",A,
  "宏观模块对预算的“宏观假设”有用：汇率、利率、大宗价格、消费景气，都是预算模型的顶层输入。",
  ["宏观假设","汇率/利率预测"]),
 ("04","qmd-skill","689","tobi/qmd-skill","https://github.com/levineam/qmd-skill",
  "Quick Markdown Search Skill，适合快速检索和分析结构化资料。",A,
  "把历史报告、会议纪要、制度文件沉淀成 Markdown 后，可秒级检索“去年这个费用是怎么定的”，解决口径追溯问题。",
  ["历史口径追溯","制度/纪要检索"]),
 ("04","dbt-agent-skills","587","dbt-labs/dbt-agent-skills","https://github.com/dbt-labs/dbt-agent-skills",
  "dbt 数据工作流、模型、测试和 Analytics Engineering。",S,
  "财务BP 最大的隐性成本是“口径打架”。dbt 的模型+测试体系能把口径写成代码并自动校验，是管理报表治理的正解。",
  ["口径治理","指标定义代码化","数据质量校验"]),
 ("04","duckdb-skills","499","duckdb/duckdb-skills","https://github.com/duckdb/duckdb-skills",
  "DuckDB 查询、文件探索、数据库挂载与数据分析工作流。",S,
  "几十万行明细（订单、费用、应收）用 Excel 会卡死。DuckDB 可本地直查 CSV/Parquet，几分钟出差异分析结果，不需要等 IT 排期。",
  ["大明细差异分析","多表关联","自助取数"]),
 ("04","csv-data-summarizer-claude-skill","404","skills-directory/csv-data-summarizer-claude-skill","https://github.com/coffeefuelbump/csv-data-summarizer-claude-skill",
  "自动分析 CSV：统计摘要、缺失值检测和 Python/pandas 可视化。",S,
  "拿到业务方发来的“脏 CSV”时的第一道工序：自动出分布、缺失、异常值，再决定怎么清洗。投产比极高。",
  ["数据体检","缺失/异常检测","快速可视化"]),

 # ---------------- 05 平面 / UI / 网页设计 ----------------
 ("05","ui-ux-pro-max-skill","90.4k","nextlevelbuilder/ui-ux-pro-max-skill","https://github.com/nextlevelbuilder/ui-ux-pro-max-skill",
  "当前设计类绝对头部：UI/UX 设计知识库、配色、字体、布局、交互、动效和多技术栈规则。",B,
  "财务BP 不做 UI，但做“数据看板”时需要配色与信息层级规则。可借用其配色/字体体系做内部看板。",
  ["内部数据看板"]),
 ("05","taste-skill","41.4k","Leonxlnx/taste-skill","https://github.com/Leonxlnx/taste-skill",
  "专门提升 AI 的视觉品味和前端审美判断，减少模板化 AI UI。",B,
  "解决“一眼看出是 AI 做的”问题。对财务材料而言，专业感比炫技重要，可用于汇报材料降“AI 味”。",
  ["汇报材料质感"]),
 ("05","huashu-design","24.2k","alchaincyf/huashu-design","https://github.com/alchaincyf/huashu-design",
  "设计哲学 + 高保真 UI + 动效 + 视觉 QA 的完整设计 Skill。",B,
  "与 01 领域重复收录。若要做财务共享中心的自助报表门户，其视觉 QA 流程可参考。",
  ["报表门户（边缘）"]),
 ("05","MengTo Skills","6.1k","MengTo/Skills","https://github.com/MengTo/Skills",
  "面向设计师和 Builder 的 Agent Skills，强调视觉参考、设计判断与高质量前端实现。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","scroll-world","4.6k","skills-directory/scroll-world","https://github.com/oso95/scroll-world",
  "高端 3D scroll-scrub Landing Page 与连续镜头式网页体验。",B,
  "对外品牌页用途，与财务分析无交集。",
  ["—"]),
 ("05","emilkowalski/skills","2.6k","emilkowalski/skills","https://github.com/emilkowalski/skills",
  "聚焦前端设计、动画、交互细节和产品界面质感。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","make-interfaces-feel-better","2k","skills-directory/make-interfaces-feel-better","https://github.com/jakubkrehel/make-interfaces-feel-better",
  "专门打磨交互手感、布局细节与界面完成度。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","designer-skills","1.6k","skills-directory/designer-skills","https://github.com/Owl-Listener/designer-skills",
  "设计 Agent Skills：视觉方向、UI 判断和产品设计输出。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","awesome-design-skills","1.3k","skills-directory/awesome-design-skills","https://github.com/bergside/awesome-design-skills",
  "设计 Skills 索引，覆盖 Codex、Cursor、Claude Design 等 Agentic Design 工具。",B,
  "索引类仓库，可作为设计资源入口，无财务用途。",
  ["—"]),
 ("05","UI Skills — Dawit Labs","<1k","dawitlabs/ui-skills","https://github.com/dawitlabs/ui-skills",
  "把可访问性、色彩、响应式设计和截图检查等 UI/UX 流程做成可复用 Skills。",B,
  "其中“截图检查”流程可迁移为“汇报材料出稿前自动截图自查”，防止表格错位。",
  ["出稿前自查"]),
 ("05","Design OS","<1k","buildermethods/design-os","https://github.com/buildermethods/design-os",
  "先确定视觉方向，再统一字体、色彩、组件、动效和页面语言。",B,
  "“先定方向再统一”的方法论可用于制定部门汇报模板规范。",
  ["汇报模板规范"]),
 ("05","Anthropic Frontend Design","官方总仓库","anthropics/claude-plugins-official","https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design",
  "官方 Frontend Design Skill，主动确定字体、配色、版式与视觉方向，减少模板化 AI 感。",A,
  "官方出品、质量稳定。适合作为“所有对外材料”的视觉基线，避免各业务线风格割裂。",
  ["对外材料视觉基线"]),

 # ---------------- 06 自媒体 / 内容创作 ----------------
 ("06","Marketing Skills — Corey Haines","50.5k","coreyhaines31/marketingskills","https://github.com/coreyhaines31/marketingskills",
  "可用于选题、内容策略、社交媒体、文案与分发，是内容运营型 AI 工作流的重要合集。",B,
  "内容营销相关。财务BP 仅在支持品牌/内容预算时接触。",
  ["内容预算（边缘）"]),
 ("06","last30days-skill","39.6k","mvanhorn/last30days-skill","https://github.com/mvanhorn/last30days-skill",
  "从真实近期社媒讨论找趋势、观点和用户语言，是内容选题研究的强前置 Skill。",B,
  "与 02 重复收录。可做消费趋势的定性输入。",
  ["消费趋势定性"]),
 ("06","marketingskills","32.9k","coreyhaines31/marketingskills","https://github.com/coreyhaines31/marketingskills",
  "内容策略、文案、社媒、SEO 与增长整合在同一营销工作流里。",B,
  "同上，重复收录。",
  ["—"]),
 ("06","humanizer","23.7k","blader/humanizer","https://github.com/blader/humanizer",
  "去 AI 味，适合公众号、博客、社媒长文和品牌内容最后润色。",S,
  "与 02 重复收录，但在此处强调“对外沟通”场景：给业务方的反馈邮件、给管理层的说明，写得像人话才有人读。",
  ["业务沟通邮件","管理层说明"]),
 ("06","Baoyu Skills","10k+","JimLiu/baoyu-skills","https://github.com/JimLiu/baoyu-skills",
  "中文内容创作非常完整的一套 Skills，覆盖文章、社交媒体、信息图、封面与视觉内容。",A,
  "“信息图”能力对财务BP 很实用：把一页纸的经营摘要做成图，比 20 页表格更容易被业务看懂。",
  ["经营一页纸","信息图简报"]),
 ("06","stop-slop","10k","hardikpandya/stop-slop","https://github.com/hardikpandya/stop-slop",
  "删除常见 AI 写作套话，让内容更像真人表达。",S,
  "与 02 重复收录。财务制度的“人话版”解释、培训材料，用它能显著降低阅读门槛。",
  ["制度人话版","培训材料"]),
 ("06","no-ai-slop","8k","skills-directory/no-ai-slop","https://github.com/petergyang/no-ai-slop",
  "清理 20+ 种 AI 写作模式，同时尽量保留原作者声音。",A,
  "比 stop-slop 更强调“保留原声”，适合在润色管理层讲话稿时使用——不能把领导的口吻改掉。",
  ["讲话稿润色"]),
 ("06","cheat-on-content","3.9k","joelhooks/cheat-on-content","https://github.com/XBuilderLAB/cheat-on-content",
  "把内容生产变成实验系统：选题、发布、反馈、迭代。",B,
  "与 03 重复收录。实验闭环思路可迁移到费用测试。",
  ["—"]),
 ("06","guizang-social-card-skill","3.3k","op7418/guizang-social-card-skill","https://github.com/op7418/guizang-social-card-skill",
  "小红书轮播图、微信长图和社交视觉卡片的专用 Skill。",A,
  "“长图”正是财务一页纸的最佳载体：月度经营简报、降本成果、预算规则说明，长图比 PPT 更易传播。",
  ["月度经营长图","降本成果宣导"]),
 ("06","social-media-skills","1.5k","skills-directory/social-media-skills",
  "https://github.com/blacktwist/social-media-skills",
  "平台化内容规划、帖子生成、Review 和 Campaign 工作流。",B,
  "与财务BP 关联弱。",
  ["—"]),

 # ---------------- 07 产品经理 / 开发 ----------------
 ("07","pm-skills — Product Compass","26.4k","phuryn/pm-skills","https://github.com/phuryn/pm-skills",
  "目前最热的专业 PM Skills Marketplace：69 Skills + 42 工作流，覆盖发现、战略、执行、发布和增长。",A,
  "财务BP 常年要给业务方案“算账”。这套框架能补齐“业务为什么这么做”的语境，让财务评审从挑数字变成评逻辑。",
  ["业务方案评审","定价策略支持"]),
 ("07","Problem Statement","7.0k","deanpeters/Product-Manager-Skills","https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/problem-statement",
  "让 AI 先明确用户、阻碍与问题价值，再进入需求与方案阶段。",A,
  "立项评审第一问：这个问题值多少钱？用它强制写清“谁的问题、多大阻碍、值多少”，可直接转成收益测算的输入。",
  ["立项收益测算","需求价值量化"]),
 ("07","Competitive Research Snapshot","7.0k","deanpeters/Product-Manager-Skills","https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/competitive-research-snapshot",
  "竞品研究时明确区分 Fact、Inference 和 Assumption，减少 AI 脑补。",S,
  "这是全场对财务BP 最“对味”的方法论：Fact/Inference/Assumption 三分法，正是敏感性分析和假设披露的底层结构。",
  ["竞品对标","假设分级披露","敏感性分析"]),
 ("07","User Story Splitting","7.0k","deanpeters/Product-Manager-Skills","https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/user-story-splitting",
  "把过大的 Feature / Epic 拆成可以独立开发、估算和交付的小型 User Stories。",A,
  "“拆到可估算”正是资本开支与项目预算的颗粒度要求。可迁移为 WBS 拆解与分期投入节奏。",
  ["项目预算拆解","分期投入"]),
 ("07","Product Manager Skills","7.0k","deanpeters/Product-Manager-Skills","https://github.com/deanpeters/Product-Manager-Skills",
  "77 个实战 PM 框架，覆盖 Discovery、用户访谈、战略、PRD、Roadmap、User Story 与 Delivery。",A,
  "77 个框架是“业务语言词典”。做 BP 时能听懂产品在说什么，沟通成本直接下降一半。",
  ["业务语言对齐","Roadmap 评审"]),
 ("07","Product-Manager-Skills / Market Intelligence","7.0k","deanpeters/Product-Manager-Skills","https://github.com/deanpeters/Product-Manager-Skills",
  "14-Skill 市场情报套件，覆盖竞争情报、调查链与持续监控。",S,
  "持续监控=可做“竞品价格/份额”月度跟踪，直接喂给收入预测与定价分析。14 个 skill 的覆盖度在情报类里最完整。",
  ["竞品价格监控","市场份额跟踪","定价分析"]),

 # ---------------- 08 理财 / 金融 / 市场分析 ----------------
 ("08","finance-skills","3.3k","himself65/finance-skills","https://github.com/himself65/finance-skills",
  "目前专业金融 Agent Skills 的代表项目：市场数据、交易、Startup/VC 与金融分析。",S,
  "04 与 08 双榜收录。金融分析模块是财务BP 做外部对标（同行业公司财务指标对比）的现成工具。",
  ["同业财务对标","上市公司数据"]),
 ("08","Startup Analysis","3.3k","himself65/finance-skills","https://github.com/himself65/finance-skills",
  "从 VC 投资人、求职者和创始人三个视角分析 Startup。",A,
  "三视角切换很有价值：同一标的，投资人看回报、创始人看估值、员工看期权。做并购/战投初筛时可快速建立判断。",
  ["并购标的初筛","战投评估"]),
 ("08","TradingView Reader","3.3k","himself65/finance-skills","https://github.com/himself65/finance-skills",
  "读取行情、期权链、Greeks、IV、Watchlist、Alerts 与图表状态。",B,
  "仅适用于有公开交易对标公司或套保需求的场景。",
  ["对标公司股价（情景）"]),
 ("08","claude-trading-skills","2k","trading-skills/claude-trading-skills",
  "https://github.com/tradermonty/claude-trading-skills",
  "交易研究、市场分析、策略复盘和风险检查。",B,
  "与 04 重复收录。",
  ["—"]),
 ("08","investorskills","1.5k","skills-directory/investorskills","https://github.com/questflowai/investorskills",
  "把投资者筛选机会、风险仓位和不确定性判断做成结构化 Skills。",A,
  "“不确定性判断”正是财务BP 在投委会上最该提供的：不是给一个数，而是给一个区间和概率。",
  ["投资机会筛选","区间与概率"]),
 ("08","AlphaGBM/skills","1k","AlphaGBM/skills","https://github.com/AlphaGBM/skills",
  "真实数据驱动的期权与市场智能工作流。",B,
  "与 04 重复收录。",
  ["—"]),
 ("08","Day1Global-Skills","928","Day1Global/Day1Global-Skills","https://github.com/star23/Day1Global-Skills",
  "美股、宏观和 Crypto 的研究 Skills。",A,
  "与 04 重复收录，宏观部分可支撑预算的宏观假设。",
  ["宏观假设"]),
 ("08","buffett-skills","641","skills-directory/buffett-skills","https://github.com/agi-now/buffett-skills",
  "把巴菲特式企业与投资分析框架封装成 AI Skills。",A,
  "护城河、自由现金流、资本回报率的分析框架，适合做长期价值判断，也可用于内部业务线的“资本效率”评估。",
  ["护城河分析","资本回报率","自由现金流"]),
 ("08","serenity-skill","573","skills-directory/serenity-skill","https://github.com/muxuuu/serenity-skill",
  "把市场新闻和公司数据转成可检验投资论点、估值检查与 Buy-side Memo。",S,
  "“可检验的投资论点”+“Buy-side Memo”是投研与战投的交付标准，可直接套用到公司内部立项备忘录。",
  ["投资论点检验","估值检查","立项备忘录"]),
 ("08","openaccountant/skills","专业财务专项","openaccountant/skills","https://github.com/openaccountant/skills",
  "44 个财务 Skills：P&L、预算、税务准备、债务与财务报告。",S,
  "全场最直接对口的一个：P&L、预算、税务、债务、财务报告——这几乎是一份财务BP 的岗位说明书。建议作为首个落地对象。",
  ["P&L 分析","预算编制","税务准备","债务管理","财务报告"]),

 # ---------------- 09 AI 剪辑 / 视频 ----------------
 ("09","OpenMontage","59.7k","calesthio/OpenMontage","https://github.com/OpenMontageInc/OpenMontage",
  "当前这一类真正的头部：Agentic Video Production System，12 条生产 Pipeline、100+ 工具、700+ Skill/知识文件。",B,
  "财务BP 制作视频的场景有限，主要是培训、制度宣导、年会汇报。若集团有财务共享中心，可用于标准化培训。",
  ["财务培训视频"]),
 ("09","html-video","4.2k","remotion-dev/html-video","https://github.com/nexu-io/html-video",
  "HTML/CSS + 数据直接生成真实 MP4，偏程序化视频生产。",B,
  "程序化生成意味可用数据驱动：把经营数据自动做成季度回顾短片，是它的想象空间。",
  ["数据驱动短视频"]),
 ("09","Generative-Media-Skills","3.9k","skills-directory/Generative-Media-Skills","https://github.com/SamurAIGPT/Generative-Media-Skills",
  "图像/视频/音频多模态 Agent Skills，适合完整媒体生产链。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","ArcReel","3.8k","arc-reel/ArcReel","https://github.com/ArcReel/ArcReel",
  "从小说/脚本到角色、分镜和视频，强调跨镜头角色一致性。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","FireRed-OpenStoryline","3.2k","FireRedTeam/FireRed-OpenStoryline","https://github.com/FireRedTeam/FireRed-OpenStoryline",
  "意图驱动的 AI 视频编辑 Agent，通过 MCP + Skills 做导演式剪辑。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","video-shotcraft","2.2k+","Vincentwei1021/video-shotcraft","https://github.com/Vincentwei1021/video-shotcraft",
  "电影感产品视频 Skill：分镜、镜头运动、节奏剪辑、声音设计和 Remotion。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","Remotion Agent Skills","4.6k","remotion-dev/skills","https://github.com/remotion-dev/skills",
  "Remotion 官方 Agent Skills：创建、动画、字幕、渲染、地图和多媒体。",B,
  "官方出品、可程序化。适合做“数字自动更新”的经营数据动画。",
  ["经营数据动画"]),
 ("09","story-to-handdrawn-video","665","skills-directory/story-to-handdrawn-video","https://github.com/gnipbao/story-to-handdrawn-video",
  "把中文故事文案或图片序列自动做成手绘日记漫画式动画。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","FFmpeg Skill","<1k","kajisho5/ffmpeg-skill","https://github.com/kajisho5/ffmpeg-skill",
  "给 AI 一套本地 FFmpeg 工作流，可做切片、拼接、字幕、调速、音频处理和批量剪辑。",B,
  "会议录像批量切片、培训视频加字幕，属于行政效率工具。",
  ["会议录像切片","培训字幕"]),
 ("09","Claude Video Editor","<100","watzing/claude-video-editor","https://github.com/watzing/claude-video-editor",
  "Whisper 转录驱动剪辑，适合口播、录屏和教程视频，自动提出删减点并可浏览器微调。",A,
  "可把经营分析会的录屏自动转成文字纪要+要点切片，省去人工整理会议纪要。",
  ["会议纪要自动化","录屏剪辑"]),
 ("09","OpenClip Agent Skills","<100","OpenClip-App/agent-skills","https://github.com/OpenClip-App/agent-skills",
  "把长视频切成带字幕 Shorts，并提供转录、格式转换、缩略图和背景移除等工具。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","Vertical Video Editing Skills","51","nopefallacy/vertical-video-editing-skills",
  "https://github.com/nopefallacy/vertical-video-editing-skills",
  "专门处理 9:16 与多比例短视频，自动做字幕、B-roll、转场和可复用风格预设。",B,
  "与财务BP 关联弱。",
  ["—"]),
]

CATS = {
 "01": ("PPT / 演示文稿", "经营会、预算评审、董事会材料的产出环节"),
 "02": ("研报 / 深度研究 / 长文", "行业判断、可行性研究、投资立项论证"),
 "03": ("市场营销 / 广告 / 推广", "收入侧归因、营销费用 ROI、渠道效率"),
 "04": ("Excel / 数据分析", "取数、清洗、差异分析、口径治理的主战场"),
 "05": ("平面 / UI / 网页设计", "数据看板与汇报材料的视觉质量"),
 "06": ("自媒体 / 内容创作", "经营一页纸、内部宣导、对外沟通表达"),
 "07": ("产品经理 / 开发", "业务方案评审、立项拆解、竞品情报"),
 "08": ("理财 / 金融 / 市场分析", "对标分析、估值、投委会与战投评估"),
 "09": ("AI 剪辑 / 视频制作", "培训、制度宣导、会议纪要自动化"),
}

SCENES = [
 ("预算与预测", "编制年度预算、滚动预测、情景建模",
  ["openaccountant/skills", "Day1Global-Skills", "investorskills", "claude-trading-skills"]),
 ("经营分析与差异归因", "月结后解释“为什么差了”，定位到业务动作",
  ["duckdb-skills", "csv-data-summarizer-claude-skill", "finance-skills", "dbt-agent-skills"]),
 ("管理报表与口径治理", "指标定义、口径统一、数据质量校验",
  ["dbt-agent-skills", "qmd-skill", "finance-skills"]),
 ("费用与投资回报", "市场费用、广告投放、活动预算的 ROI 审计",
  ["claude-ads", "NotFair", "Marketing Skills — Corey Haines", "cheat-on-content"]),
 ("定价与毛利", "价格带、折扣政策、客户/产品盈利结构",
  ["Product-Manager-Skills / Market Intelligence", "pm-skills — Product Compass", "Competitive Research Snapshot"]),
 ("立项与投资评估", "资本开支、新业务、并购标的的可行性论证",
  ["Deep Research — PsChina", "serenity-skill", "Startup Analysis", "Problem Statement", "buffett-skills"]),
 ("管理层汇报", "经营分析会、预算答辩、董事会材料",
  ["PPT Master", "guizang-ppt-skill", "frontend-slides", "guizang-social-card-skill", "Baoyu Skills"]),
 ("对外沟通与文本", "业务反馈、制度说明、邮件与讲稿",
  ["humanizer", "stop-slop", "no-ai-slop", "Anthropic Frontend Design"]),
]

TIER_META = {
 "S": ("直接对口", "岗位职责内可直接落地，建议优先立项试用", "#1f6f4a"),
 "A": ("强潜在", "需组合或改造后使用，价值点多但非开箱即用", "#9a6b1f"),
 "B": ("边缘 / 情景", "特定场景才用得上，或仅提供方法论迁移", "#6b7a8d"),
}

VERIFY = {
 "SamurAIGPT/Generative-Media-Skills",
 "blacktwist/social-media-skills",
 "muxuuu/serenity-skill",
}

items = []
for i, (cat, name, stars, repo, url, desc, tier, fp, tags) in enumerate(RAW, 1):
    # 页面上展示的仓库地址（真实可访问的）
    real = url.replace("https://github.com/", "")
    real_repo = "/".join(real.split("/")[:2])
    need_verify = real_repo in VERIFY
    items.append(dict(id=i, cat=cat, name=name, stars=stars, repo=repo, url=url,
                      desc=desc, tier=tier, fp=fp, tags=tags,
                      catname=CATS[cat][0],
                      original_repo=repo,
                      verify=need_verify))

assert len(items) == 90, len(items)
data_json = json.dumps(items, ensure_ascii=False, indent=1)

counts = {t: sum(1 for x in items if x["tier"] == t) for t in "SAB"}
scenes_json = json.dumps([{"t": t, "d": d, "s": s} for t, d, s in SCENES], ensure_ascii=False)
tier_json = json.dumps({k: {"label": v[0], "desc": v[1], "color": v[2]} for k, v in TIER_META.items()}, ensure_ascii=False)
cat_json = json.dumps({k: {"name": v[0], "note": v[1]} for k, v in CATS.items()}, ensure_ascii=False)

HTML = None

# ---- 模板 ----
tpl = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GitHub 各领域 Top Skills × 财务BP · 相关性地图</title>
<meta name="description" content="从 GitHub 各领域 Top Skills 榜单中，筛出与财务BP 直接相关、可能相关、潜在相关的 Skill，按场景重新组织。">
<style>
:root{
  --paper:#f6f7f9; --card:#ffffff; --ink:#0f172a; --ink2:#334155; --muted:#5f6b7a;
  --line:#e2e8f0; --line2:#edf1f6;
  --s:#0f7a54; --a:#b26a10; --b:#64748b;
  --s-bg:#e8f6ef; --a-bg:#fdf3e3; --b-bg:#eef2f7;
  --shadow:0 1px 2px rgba(15,23,42,.05),0 2px 8px -4px rgba(15,23,42,.10);
  --r:3px; --side:250px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:var(--paper);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Segoe UI",sans-serif;
  font-size:14.5px;line-height:1.62;-webkit-font-smoothing:antialiased;
}
a{color:inherit}
.n{font-variant-numeric:tabular-nums;font-feature-settings:"tnum"}

/* ================= layout ================= */
.app{display:flex;align-items:flex-start;min-height:100vh}

/* ================= sidebar ================= */
.side{
  width:var(--side);flex:0 0 var(--side);position:sticky;top:0;height:100vh;
  background:#0f172a;color:#cbd5e1;display:flex;flex-direction:column;
  padding:22px 0 0;overflow-y:auto;
}
.side::-webkit-scrollbar{width:6px}
.side::-webkit-scrollbar-thumb{background:#334155;border-radius:3px}
.brand{padding:0 20px 18px;border-bottom:1px solid #1e293b}
.brand .m{display:flex;align-items:center;gap:9px}
.brand svg{width:22px;height:22px;flex:none}
.brand b{font-size:14.5px;color:#f8fafc;font-weight:700;letter-spacing:.01em;line-height:1.3}
.brand i{display:block;font-style:normal;font-size:11px;color:#64748b;margin-top:5px;letter-spacing:.06em;text-transform:uppercase}

.nav{padding:14px 12px;border-bottom:1px solid #1e293b}
.nav a{
  display:flex;align-items:center;gap:9px;padding:7px 9px;border-radius:2px;
  color:#94a3b8;text-decoration:none;font-size:13.5px;transition:.15s;
}
.nav a:hover{background:#1e293b;color:#e2e8f0}
.nav a.on{background:#1e293b;color:#fff;box-shadow:inset 2px 0 0 #38bdf8}
.nav a .b{width:3px;height:14px;border-radius:2px;background:currentColor;opacity:.5;flex:none}

.sgroup{padding:14px 12px 6px}
.sgroup h4{
  margin:0 0 8px;padding:0 9px;font-size:10.5px;letter-spacing:.13em;
  text-transform:uppercase;color:#64748b;font-weight:700;
}
.tbtn{
  display:flex;align-items:center;gap:8px;width:100%;padding:6px 9px;margin-bottom:3px;
  background:none;border:0;border-radius:2px;color:#94a3b8;font-family:inherit;
  font-size:13px;cursor:pointer;text-align:left;transition:.15s;
}
.tbtn:hover{background:#1e293b;color:#e2e8f0}
.tbtn .sw{width:8px;height:8px;border-radius:2px;flex:none}
.tbtn .c{margin-left:auto;font-size:11px;opacity:.65}
.tbtn[aria-pressed="true"]{background:#1e293b;color:#fff}
.tbtn[aria-pressed="true"] .c{opacity:.9}

.cbtn{
  display:flex;align-items:center;gap:8px;width:100%;padding:5.5px 9px;margin-bottom:2px;
  background:none;border:0;border-radius:2px;color:#94a3b8;font-family:inherit;
  font-size:12.5px;cursor:pointer;text-align:left;transition:.15s;line-height:1.4;
}
.cbtn:hover{background:#1e293b;color:#e2e8f0}
.cbtn .dot{width:7px;height:7px;border-radius:50%;flex:none}
.cbtn .c{margin-left:auto;font-size:11px;opacity:.6}
.cbtn[aria-pressed="true"]{background:#1e293b;color:#fff;font-weight:600}

.sfoot{margin-top:auto;padding:14px 20px 18px;border-top:1px solid #1e293b;font-size:11px;color:#475569;line-height:1.6}
.sfoot a{color:#94a3b8;text-decoration:none;border-bottom:1px solid #334155}
.sfoot a:hover{color:#fff}

/* ================= main ================= */
main{flex:1;min-width:0;padding-bottom:70px}

/* ---- hero ---- */
.hero{
  position:relative;overflow:hidden;padding:46px 48px 0;
  background:#fff;border-bottom:1px solid var(--line);
}
.hero::before{
  content:"";position:absolute;inset:0;pointer-events:none;
  background:
    radial-gradient(circle at 88% -10%,rgba(56,189,248,.10),transparent 45%),
    radial-gradient(circle at 62% 120%,rgba(15,122,84,.08),transparent 50%),
    linear-gradient(180deg,#fff,#fbfcfe);
}
.hero>*{position:relative}
.kicker{
  display:inline-flex;align-items:center;gap:9px;font-size:11px;letter-spacing:.15em;
  text-transform:uppercase;color:#0f7a54;font-weight:700;
}
.kicker .d{width:6px;height:6px;border-radius:50%;background:#0f7a54;box-shadow:0 0 0 3px rgba(15,122,84,.14)}
h1{
  font-size:clamp(27px,3.4vw,40px);line-height:1.18;margin:14px 0 0;
  font-weight:800;letter-spacing:-.025em;
}
h1 em{font-style:normal;color:#0f7a54}
.lede{max-width:660px;color:var(--ink2);font-size:15px;margin:14px 0 0}
.lede b{color:var(--ink);font-weight:700}

.stats{display:flex;flex-wrap:wrap;gap:10px;margin:30px 0 34px}
.stat{
  flex:1 1 118px;min-width:118px;background:#fff;border:1px solid var(--line);
  border-radius:var(--r);padding:13px 15px;position:relative;overflow:hidden;
}
.stat::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--c,#cbd5e1)}
.stat .v{font-size:26px;font-weight:800;line-height:1.1;letter-spacing:-.03em;color:var(--c,var(--ink))}
.stat .k{font-size:11.5px;color:var(--muted);margin-top:2px;letter-spacing:.01em}
.stat.t-s{--c:var(--s)} .stat.t-a{--c:var(--a)} .stat.t-b{--c:var(--b)} .stat.t-n{--c:#0f172a}

/* ---- section ---- */
section{padding:40px 48px 0}
.sec-head{display:flex;align-items:baseline;gap:12px;margin-bottom:4px}
.sec-head h2{font-size:19px;margin:0;font-weight:800;letter-spacing:-.015em;display:flex;align-items:center;gap:9px}
.sec-head h2 .bar{width:3px;height:16px;border-radius:2px;background:#0f172a}
.sec-head .tag{font-size:10.5px;color:var(--muted);letter-spacing:.11em;text-transform:uppercase;font-weight:600}
.sec-note{color:var(--muted);font-size:13px;margin:4px 0 18px;max-width:720px}

/* ---- scene rows ---- */
.scenes{border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff}
.srow{display:flex;align-items:stretch;border-bottom:1px solid var(--line2);transition:.15s}
.srow:last-child{border-bottom:0}
.srow:hover{background:#fcfdfe}
.srow .lbl{
  flex:0 0 220px;padding:13px 16px;border-right:1px solid var(--line2);
  background:linear-gradient(90deg,var(--cbg),transparent);
  display:flex;gap:9px;align-items:flex-start;
}
.srow .lbl .ic{
  width:22px;height:22px;border-radius:2px;flex:none;display:grid;place-items:center;
  background:var(--c);margin-top:1px;
}
.srow .lbl .ic svg{width:13px;height:13px;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.srow .lbl b{display:block;font-size:13.5px;font-weight:700;line-height:1.4;color:var(--ink)}
.srow .lbl i{display:block;font-style:normal;font-size:11.5px;color:var(--muted);margin-top:1px;line-height:1.45}
.srow .chips{padding:11px 16px;display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.chip{
  font-size:11.5px;padding:3px 9px;border-radius:2px;font-family:inherit;
  background:#f1f5f9;color:var(--ink2);border:1px solid #e2e8f0;
  cursor:pointer;transition:.14s;line-height:1.55;white-space:nowrap;
}
.chip:hover{background:var(--ink);color:#fff;border-color:var(--ink)}

/* ---- toolbar ---- */
.toolbar{
  position:sticky;top:0;z-index:30;margin:0 -48px 0;padding:14px 48px;
  background:rgba(246,247,249,.93);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
  border-bottom:1px solid var(--line);
}
.trow{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.search{flex:1 1 260px;min-width:190px;position:relative}
.search input{
  width:100%;padding:8px 12px 8px 33px;font-size:13.5px;font-family:inherit;
  border:1px solid var(--line);border-radius:2px;background:#fff;color:var(--ink);
  outline:none;transition:.15s;
}
.search input:focus{border-color:#0f7a54;box-shadow:0 0 0 3px rgba(15,122,84,.10)}
.search svg{position:absolute;left:11px;top:50%;transform:translateY(-50%);width:14px;height:14px;
  stroke:var(--muted);fill:none;stroke-width:2}
.sel{
  font-family:inherit;font-size:13px;padding:8px 9px;border:1px solid var(--line);
  border-radius:2px;background:#fff;color:var(--ink2);cursor:pointer;outline:none;
}
.sel:focus{border-color:#0f7a54}
.tcount{font-size:12.5px;color:var(--muted);margin-left:auto;white-space:nowrap}
.tcount b{color:var(--ink);font-weight:700}

/* ---- cards ---- */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(318px,1fr));gap:11px;margin-top:16px}
.card{
  background:var(--card);border:1px solid var(--line);border-left:3px solid var(--tc,#cbd5e1);
  border-radius:var(--r);padding:14px 15px 12px;box-shadow:var(--shadow);
  display:flex;flex-direction:column;position:relative;transition:.16s;scroll-margin-top:80px;
}
.card:hover{box-shadow:0 2px 4px rgba(15,23,42,.06),0 10px 22px -12px rgba(15,23,42,.22);transform:translateY(-1px)}
.card.t-s{--tc:var(--s)} .card.t-a{--tc:var(--a)} .card.t-b{--tc:var(--b)}
.card.flash{animation:flash 1.5s ease}
@keyframes flash{
  0%,100%{box-shadow:var(--shadow)}
  15%,55%{box-shadow:0 0 0 3px rgba(15,122,84,.35),0 8px 20px -8px rgba(15,23,42,.25)}
}
.ctop{display:flex;align-items:flex-start;gap:8px;margin-bottom:6px}
.cid{
  font-size:10.5px;color:var(--muted);font-variant-numeric:tabular-nums;flex:none;
  border:1px solid var(--line);border-radius:2px;padding:0 4px;margin-top:2px;line-height:1.6;
}
.cname{font-size:14.5px;font-weight:700;line-height:1.38;margin:0;flex:1;letter-spacing:-.01em;word-break:break-word}
.cname a{text-decoration:none;display:inline-flex;align-items:center;gap:4px}
.cname a:hover{color:#0f7a54}
.cname a svg{width:11px;height:11px;stroke:currentColor;fill:none;stroke-width:2;opacity:.4;flex:none}
.cname a:hover svg{opacity:.9}
.star{font-size:11px;color:var(--a);font-weight:700;white-space:nowrap;flex:none;
  margin-top:2px;font-variant-numeric:tabular-nums;background:var(--a-bg);
  border-radius:2px;padding:1px 5px;line-height:1.6}
.cdesc{font-size:12.5px;color:var(--muted);margin:0 0 10px;line-height:1.58}
.fp{
  font-size:12.5px;line-height:1.6;color:var(--ink);
  background:#f8fafc;border-left:2px solid var(--tc,#cbd5e1);
  padding:8px 10px;border-radius:0 2px 2px 0;margin:0 0 10px;
}
.fp b{
  display:block;font-size:9.5px;letter-spacing:.11em;text-transform:uppercase;
  color:var(--muted);font-weight:800;margin-bottom:3px;
}
.cfoot{margin-top:auto;display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.badge{font-size:10.5px;font-weight:800;padding:1.5px 7px;border-radius:2px;letter-spacing:.02em;line-height:1.7}
.b-s{background:var(--s-bg);color:var(--s)} .b-a{background:var(--a-bg);color:var(--a)} .b-b{background:var(--b-bg);color:var(--b)}
.catp{
  font-size:10.5px;color:var(--ink2);background:#f1f5f9;padding:1.5px 7px;border-radius:2px;
  border:1px solid #e8edf4;display:inline-flex;align-items:center;gap:4px;line-height:1.7;
}
.catp .dot{width:5px;height:5px;border-radius:50%;flex:none}
.vfy{font-size:10.5px;font-weight:700;padding:1.5px 7px;border-radius:2px;color:#8a3d0f;
  background:#fdf1e7;border:1px solid #f0cdb0;cursor:help;line-height:1.7}
.tagx{font-size:10.5px;color:var(--muted);background:#fff;padding:1.5px 7px;border-radius:2px;
  border:1px dashed #dbe3ec;line-height:1.7}

.empty{text-align:center;padding:64px 20px;color:var(--muted)}
.empty b{display:block;font-size:15px;color:var(--ink);margin-bottom:4px}

/* ---- method ---- */
.method{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:26px 28px;margin-top:16px}
.method h3{
  margin:0 0 4px;font-size:13.5px;font-weight:800;display:flex;align-items:center;gap:8px;
  letter-spacing:.01em;
}
.method h3 .no{
  width:18px;height:18px;border-radius:2px;background:#0f172a;color:#fff;font-size:10.5px;
  display:grid;place-items:center;flex:none;font-weight:800;
}
.method h3:not(:first-child){margin-top:22px}
.method p{margin:6px 0 0;font-size:13px;color:var(--ink2);line-height:1.7}
.method ul{margin:7px 0 0;padding-left:17px;font-size:13px;color:var(--ink2);line-height:1.75}
.method li{margin:4px 0}
.method code{
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;
  background:#f1f5f9;padding:1px 4px;border-radius:2px;color:#0f172a;
}
.tlegend{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.tl{flex:1 1 200px;border:1px solid var(--line);border-radius:var(--r);padding:11px 13px;background:#fcfdfe}
.tl .h{display:flex;align-items:center;gap:7px;font-size:12.5px;font-weight:800}
.tl .h i{width:9px;height:9px;border-radius:2px;display:block;flex:none}
.tl p{font-size:11.5px;color:var(--muted);margin:3px 0 0;line-height:1.55}

footer.mainfoot{
  margin:44px 48px 0;padding-top:18px;border-top:1px solid var(--line);
  color:var(--muted);font-size:12px;display:flex;flex-wrap:wrap;gap:6px 20px;justify-content:space-between;
}
footer.mainfoot a{color:var(--ink2);text-decoration:none;border-bottom:1px solid var(--line)}
footer.mainfoot a:hover{color:#0f7a54;border-color:#0f7a54}

.menubtn{display:none}
@media (max-width:1000px){
  :root{--side:0px}
  .app{display:block}
  .side{
    position:static;width:100%;height:auto;flex:none;padding-bottom:8px;
  }
  .side .sgroup, .side .sfoot{display:none}
  .nav{display:flex;gap:4px;overflow-x:auto;padding:10px 12px;border-bottom:0}
  .nav a{white-space:nowrap;font-size:13px}
  .hero,section{padding-left:22px;padding-right:22px}
  .toolbar{margin:0 -22px;padding:12px 22px}
  footer.mainfoot{margin-left:22px;margin-right:22px}
  .srow{flex-direction:column}
  .srow .lbl{flex:none;border-right:0;border-bottom:1px solid var(--line2);padding:10px 14px}
  .srow .chips{padding:9px 14px}
}
@media (max-width:620px){
  .grid{grid-template-columns:1fr}
  h1{font-size:25px}
  .hero{padding-top:32px}
  .stat{flex-basis:calc(50% - 5px);min-width:0}
}
@media print{
  .side,.toolbar,.chip{display:none}
  .card{break-inside:avoid;box-shadow:none}
  body{background:#fff}
}
</style>
</head>
<body>
<div class="app">

<aside class="side">
  <div class="brand">
    <div class="m">
      <svg viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
        <path d="M3 20h18"/><rect x="5" y="12" width="3.4" height="8" rx="0.6"/>
        <rect x="10.3" y="8" width="3.4" height="12" rx="0.6"/><rect x="15.6" y="4" width="3.4" height="16" rx="0.6"/>
      </svg>
      <b>Finance BP<br>Skill Map</b>
    </div>
    <i>9 Domains · 90 Skills</i>
  </div>

  <nav class="nav" id="nav">
    <a href="#top" class="on"><span class="b"></span>概览</a>
    <a href="#scenes"><span class="b"></span>场景地图</a>
    <a href="#list"><span class="b"></span>Skill 清单</a>
    <a href="#method"><span class="b"></span>口径说明</a>
  </nav>

  <div class="sgroup">
    <h4>相关性</h4>
    <div id="tiers"></div>
  </div>

  <div class="sgroup">
    <h4>领域</h4>
    <div id="cats"></div>
  </div>

  <div class="sfoot">
    <div>数据源：PDF 榜单快照<br>星数为原文口径</div>
    <div style="margin-top:8px">
      <a href="https://canghaimansui.github.io/finance-bp-skill-map/" target="_blank" rel="noopener noreferrer">在线版</a> ·
      <a href="https://github.com/canghaimansui/finance-bp-skill-map" target="_blank" rel="noopener noreferrer">GitHub</a>
    </div>
  </div>
</aside>

<main id="top">

  <header class="hero">
    <div class="kicker"><span class="d"></span>Research Index · 2025 Snapshot</div>
    <h1>GitHub 各领域 Top Skills<br><em>× 财务BP 相关性地图</em></h1>
    <p class="lede">
      从 9 个领域的 90 个热门 Skill 中，筛出与财务BP 工作<b>直接相关</b>、<b>可能相关</b>与<b>潜在相关</b>的条目，
      按财务BP 的真实交付场景重新组织，而不是按 GitHub 的星数排名。
    </p>
    <div class="stats">
      <div class="stat t-n"><div class="v n">90</div><div class="k">收录 Skill 总数</div></div>
      <div class="stat t-s"><div class="v n">__S__</div><div class="k">直接对口</div></div>
      <div class="stat t-a"><div class="v n">__A__</div><div class="k">强潜在</div></div>
      <div class="stat t-b"><div class="v n">__B__</div><div class="k">边缘 / 情景</div></div>
    </div>
  </header>

  <section id="scenes">
    <div class="sec-head"><h2><span class="bar"></span>财务BP 场景地图</h2><span class="tag">Scene → Skill</span></div>
    <p class="sec-note">不按 GitHub 的领域分类看，而按财务BP 一年里真正要交的东西看。点击任一 Skill，下方清单会定位到对应卡片。</p>
    <div class="scenes" id="scenebox"></div>
  </section>

  <section id="list" style="padding-top:34px">
    <div class="toolbar">
      <div class="trow">
        <div class="search">
          <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
          <input id="q" type="search" placeholder="搜索 Skill 名称、仓库、场景、说明…" autocomplete="off">
        </div>
        <select class="sel" id="sort">
          <option value="rel">按相关性排序</option>
          <option value="star">按星数排序</option>
          <option value="cat">按领域排序</option>
          <option value="name">按名称排序</option>
        </select>
        <span class="tcount"><b id="shown">90</b> / 90 条</span>
      </div>
    </div>

    <div class="sec-head" style="margin-top:18px"><h2><span class="bar"></span>Skill 清单</h2></div>
    <p class="sec-note">“财务BP 用途”栏为本文档的判断，不是原仓库的官方描述。</p>
    <div class="grid" id="grid"></div>
    <div class="empty" id="empty" hidden><b>没有匹配的结果</b>换个关键词，或放宽筛选条件。</div>
  </section>

  <section id="method">
    <div class="sec-head"><h2><span class="bar"></span>筛选口径与使用建议</h2></div>
    <p class="sec-note">说明这份清单怎么来的，以及哪些值得先动手。</p>
    <div class="method">
      <h3><span class="no">A</span>分级标准</h3>
      <div class="tlegend" id="legend"></div>

      <h3><span class="no">B</span>为什么很多“高分”Skill 被判成 B</h3>
      <p>榜单热度衡量的是 GitHub 上的通用关注度，不等于岗位匹配度。设计类、视频类里有大量 30k+ 的项目，但财务BP 一年也用不到几次；
      反过来 <code>openaccountant/skills</code> 星数标为“专业财务专项”而非具体数字，却是全场最对口的一个。
      所以本表用 <b>tier（相关性）</b> 而不是 star 排序。</p>

      <h3><span class="no">C</span>建议的落地顺序</h3>
      <ul>
        <li><b>第一梯队（两周内可验证）</b>：<code>csv-data-summarizer</code> 处理业务方发来的脏表 → <code>duckdb-skills</code> 跑大明细关联 → <code>ppt-master</code> 出经营会材料。</li>
        <li><b>第二梯队（一个季度内做深）</b>：<code>openaccountant/skills</code> 对齐 P&amp;L 与预算口径；<code>dbt-agent-skills</code> 把指标定义写成可测试的模型；<code>competitive-research-snapshot</code> 的 Fact/Inference/Assumption 三分法直接改成立项模板。</li>
        <li><b>第三梯队（按需取用）</b>：<code>PsChina/deep-research</code>、<code>serenity-skill</code> 用于投委会前夜；<code>humanizer</code> / <code>stop-slop</code> 用于所有对外文本的最后一公里。</li>
      </ul>

      <h3><span class="no">D</span>原 PDF 的链接错误（已修正 26 处，逐条验证）</h3>
      <p>原榜单 71 个仓库链接中有 <b>26 个指向不存在的仓库</b>，绝大多数是作者名写错。本站已全部替换为真实地址，
      并逐一调用 GitHub API 与 HTTP 校验，当前 <b>75 个链接全部返回 200，无重定向</b>。</p>
      <ul>
        <li><b>整批错误</b>：原 PDF 中 13 个条目挂在 <code>skills-directory/*</code> 名下，该组织实际只有 2 个无关仓库。
        真实仓库分散在个人账号，如 <code>csv-data-summarizer</code> 实为 <code>coffeefuelbump</code> 名下、<code>buffett-skills</code> 实为 <code>agi-now</code> 名下。</li>
        <li><b>作者名错</b>：<code>Anil-matcha/Auto-claude-code-research-in-sleep</code> 实为 <code>wanshuiyin</code> 名下；
        <code>joelhooks/cheat-on-content</code> 实为 <code>XBuilderLAB</code> 名下；<code>tobi/qmd-skill</code> 实为 <code>levineam</code> 名下。</li>
        <li><b>仓库已改名</b>：<code>calesthio/OpenMontage</code> → <code>OpenMontageInc/OpenMontage</code>；
        <code>K-Dense-AI/claude-scientific-skills</code> → <code>K-Dense-AI/scientific-agent-skills</code>（这也解释了 PDF 中两条并列的原因）。</li>
      </ul>

      <h3><span class="no">E</span>星数口径与三处存疑</h3>
      <p>页面星数<b>保留 PDF 原文口径</b>，未做实时校准。实测发现原榜单星数普遍低于当前真实值（例如
      <code>ui-ux-pro-max-skill</code> 标 90.4k、实际约 156k；<code>emilkowalski/skills</code> 标 2.6k、实际约 61k），
      说明该 PDF 并非同一时点快照，仅可作粗略参考。<b>请勿引用本页星数作为权威数据。</b></p>
      <p>其中 3 条按名称匹配到的仓库星数与原榜差距过大，可能并非同一项目，已在卡片上标注 <b>「待核实」</b>：
      <code>Generative-Media-Skills</code>、<code>social-media-skills</code>、<code>serenity-skill</code>。</p>

      <h3><span class="no">F</span>榜单结构问题</h3>
      <ul>
        <li>第 02 类中“claude-scientific-skills”与“scientific-agent-skills”实为<b>同一仓库</b>（已改名），确为重复收录。</li>
        <li>“Marketing Skills — Corey Haines”与“marketingskills”链接相同，同样为重复条目。</li>
        <li>第 04 类标题为“Excel / 数据分析”，但入选条目几乎全是金融与交易类，真正处理数据的 Skill（duckdb、dbt、csv）反而排在末位。</li>
      </ul>

      <h3><span class="no">G</span>免责声明</h3>
      <p>本页面为个人整理与研究用途，与上述任何仓库作者无隶属关系，不构成对任何项目安全性、可用性或授权条款的背书。
      各仓库的开源许可证（MIT / Apache-2.0 / 商业限制等）请在使用前自行核对。</p>
    </div>
  </section>

  <footer class="mainfoot">
    <div>数据源：<b>GitHub 各领域topSkills 1-9.pdf</b>（9 个领域 / 90 个条目）· 整理视角：财务BP</div>
    <div>生成于 <span id="build"></span> ·
      <a href="https://github.com/canghaimansui/finance-bp-skill-map" target="_blank" rel="noopener noreferrer">GitHub 仓库</a> ·
      <a href="https://canghaimansui.github.io/finance-bp-skill-map/" target="_blank" rel="noopener noreferrer">在线版</a>
    </div>
  </footer>

</main>
</div>

<script>
const DATA = __DATA__;
const SCENES = __SCENES__;
const TIERS = __TIERS__;
const CATS = __CATS__;
const BUILD = "__BUILD__";

const COLOR = {
  "01":"#c2410c","02":"#1d4ed8","03":"#be185d","04":"#0f766e","05":"#7c3aed",
  "06":"#b45309","07":"#0369a1","08":"#15803d","09":"#9333ea"
};
const SOFT = {
  "01":"#fdf0e8","02":"#eef2ff","03":"#fdf0f5","04":"#e9f7f4","05":"#f3eefe",
  "06":"#fdf5e6","07":"#eaf4fb","08":"#eaf6ee","09":"#f6edfe"
};
const SCENE_C = ["#0f7a54","#1d4ed8","#0f766e","#b26a10","#7c3aed","#be185d","#0369a1","#c2410c"];

const $ = s => document.querySelector(s);
const state = { q:"", tiers:new Set(), cat:"", sort:"rel" };

/* ---------- icons ---------- */
const ICON = {
  "01":'<path d="M3 4h18v11H3z"/><path d="M12 15v4"/><path d="M8 19h8"/>',
  "02":'<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
  "03":'<path d="M3 11l14-7-4 14-3-5-7-2z"/>',
  "04":'<path d="M3 20h18"/><rect x="5" y="11" width="3.5" height="9"/><rect x="10.2" y="7" width="3.5" height="13"/><rect x="15.5" y="13" width="3.5" height="7"/>',
  "05":'<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6L3.3 9.3l6.1-.7z"/>',
  "06":'<path d="M4 20l3-1 10-10a2.1 2.1 0 0 0-3-3L4 16v4z"/><path d="M14 6l3 3"/>',
  "07":'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><path d="M8 13h3"/>',
  "08":'<path d="M3 17l5-6 4 4 5-7 4 5"/><path d="M3 21h18"/>',
  "09":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9l5 3-5 3z"/>'
};
const svgIcon = c => `<svg viewBox="0 0 24 24" stroke-linecap="round" stroke-linejoin="round">${ICON[c]||"<circle cx='12' cy='12' r='8'/>"}</svg>`;
const SCENE_PATHS = [
  '<path d="M12 3v18"/><path d="M5 7h14"/><path d="M7 12h10"/><path d="M9 17h6"/>',
  '<path d="M4 19V9"/><path d="M10 19V5"/><path d="M16 19v-7"/><path d="M22 19H2"/>',
  '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18"/><path d="M9 10v10"/>',
  '<circle cx="12" cy="12" r="8"/><path d="M12 7v10"/><path d="M9.5 9.5h4a1.8 1.8 0 0 1 0 3.6h-3a1.8 1.8 0 0 0 0 3.6h4"/>',
  '<path d="M20.6 13.4L12 22l-8.6-8.6a5 5 0 0 1 7.1-7.1l1.5 1.5 1.5-1.5a5 5 0 0 1 7.1 7.1z"/>',
  '<path d="M3 7l9-4 9 4-9 4z"/><path d="M3 12l9 4 9-4"/><path d="M3 17l9 4 9-4"/>',
  '<rect x="3" y="3" width="18" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
  '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4L3 21l1.1-3.6A8.4 8.4 0 1 1 21 11.5z"/>'
];
const SCENE_ICON = i => `<svg viewBox="0 0 24 24" stroke-linecap="round" stroke-linejoin="round">${SCENE_PATHS[i%SCENE_PATHS.length]}</svg>`;

/* ---------- scenes ---------- */
const scenebox = $("#scenebox");
SCENES.forEach((sc,i)=>{
  const c = SCENE_C[i % SCENE_C.length];
  const row = document.createElement("div");
  row.className = "srow";
  row.style.setProperty("--c", c);
  row.style.setProperty("--cbg", c + "0d");
  row.innerHTML = `
    <div class="lbl">
      <span class="ic">${SCENE_ICON(i)}</span>
      <span><b>${sc.t}</b><i>${sc.d}</i></span>
    </div>
    <div class="chips">${sc.s.map(n=>`<span class="chip" data-name="${n.replace(/"/g,"&quot;")}">${n}</span>`).join("")}</div>`;
  scenebox.appendChild(row);
});

/* ---------- sidebar tier buttons ---------- */
const tiersEl = $("#tiers");
const mkTier = (label,val,count,color) => {
  const b = document.createElement("button");
  b.className = "tbtn"; b.type="button"; b.setAttribute("aria-pressed","false");
  if(val) b.dataset.tier = val;
  b.innerHTML = `<span class="sw" style="background:${color}"></span>${label}<span class="c">${count}</span>`;
  b.onclick = ()=>{
    if(!val) state.tiers.clear();
    else state.tiers.has(val) ? state.tiers.delete(val) : state.tiers.add(val);
    render();
  };
  return b;
};
tiersEl.appendChild(mkTier("全部", "", DATA.length, "#0f172a"));
["S","A","B"].forEach(t=>{
  tiersEl.appendChild(mkTier(TIERS[t].label, t, DATA.filter(x=>x.tier===t).length, TIERS[t].color));
});

/* ---------- sidebar category buttons ---------- */
const catsEl = $("#cats");
Object.keys(CATS).forEach(k=>{
  const cnt = DATA.filter(x=>x.cat===k).length;
  const b = document.createElement("button");
  b.className="cbtn"; b.type="button"; b.setAttribute("aria-pressed","false");
  b.dataset.cat = k;
  b.innerHTML = `<span class="dot" style="background:${COLOR[k]}"></span>${CATS[k].name}<span class="c">${cnt}</span>`;
  b.onclick = ()=>{ state.cat = state.cat===k ? "" : k; render(); };
  catsEl.appendChild(b);
});

/* ---------- legend ---------- */
$("#legend").innerHTML = ["S","A","B"].map(t=>`
  <div class="tl"><div class="h"><i style="background:${TIERS[t].color}"></i>${t} · ${TIERS[t].label}</div>
  <p>${TIERS[t].desc}</p></div>`).join("");

/* ---------- inputs ---------- */
$("#q").addEventListener("input", e=>{ state.q = e.target.value.trim().toLowerCase(); render(); });
$("#sort").addEventListener("change", e=>{ state.sort = e.target.value; render(); });

/* ---------- chip -> locate card ---------- */
scenebox.addEventListener("click", e=>{
  const chip = e.target.closest(".chip"); if(!chip) return;
  const name = chip.dataset.name;
  state.q = ""; state.tiers.clear(); state.cat = "";
  $("#q").value = ""; render();
  const card = [...document.querySelectorAll("article.card")].find(c=>c.dataset.name===name);
  if(card){
    card.scrollIntoView({behavior:"smooth",block:"center"});
    card.classList.remove("flash"); void card.offsetWidth; card.classList.add("flash");
    setTimeout(()=>card.classList.remove("flash"),1600);
  }
});

const esc = s => String(s).replace(/[&<>"]/g, m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[m]));

function starVal(s){
  if(!s) return -1;
  const t = String(s).replace(/[+＋]/g,"").trim();
  const m = t.match(/^([\d.]+)\s*([kKmM])?$/);
  if(!m) return -1;
  let v = parseFloat(m[1]);
  if(m[2] && m[2].toLowerCase()==="k") v *= 1000;
  if(m[2] && m[2].toLowerCase()==="m") v *= 1e6;
  return v;
}
const TIER_ORDER = {S:0,A:1,B:2};

function sortList(a,b){
  if(state.sort==="star"){
    const d = starVal(b.stars)-starVal(a.stars);
    if(d) return d;
  } else if(state.sort==="name"){
    return a.name.localeCompare(b.name,"zh");
  } else if(state.sort==="cat"){
    if(a.cat!==b.cat) return a.cat.localeCompare(b.cat);
    if(TIER_ORDER[a.tier]!==TIER_ORDER[b.tier]) return TIER_ORDER[a.tier]-TIER_ORDER[b.tier];
    return a.id-b.id;
  } else {
    if(TIER_ORDER[a.tier]!==TIER_ORDER[b.tier]) return TIER_ORDER[a.tier]-TIER_ORDER[b.tier];
    if(a.cat!==b.cat) return a.cat.localeCompare(b.cat);
    return a.id-b.id;
  }
  return a.id-b.id;
}

function render(){
  const q = state.q;
  let list = DATA.filter(d=>{
    if(state.tiers.size && !state.tiers.has(d.tier)) return false;
    if(state.cat && d.cat !== state.cat) return false;
    if(!q) return true;
    const hay = [d.name,d.repo,d.desc,d.fp,d.catname,d.stars,...d.tags].join(" ").toLowerCase();
    return hay.includes(q);
  }).sort(sortList);

  document.querySelectorAll(".tbtn").forEach(b=>{
    const t=b.dataset.tier;
    b.setAttribute("aria-pressed", t ? (state.tiers.has(t)?"true":"false") : (state.tiers.size===0?"true":"false"));
  });
  document.querySelectorAll(".cbtn").forEach(b=>{
    b.setAttribute("aria-pressed", b.dataset.cat===state.cat ? "true":"false");
  });

  $("#grid").innerHTML = list.map(d=>{
    const c = COLOR[d.cat] || "#64748b";
    const showRepo = d.repo !== d.name && !d.url.endsWith(d.repo);
    return `
    <article class="card t-${d.tier.toLowerCase()}" data-name="${esc(d.name)}">
      <div class="ctop">
        <span class="cid">${d.cat}-${String(d.id).padStart(2,"0")}</span>
        <h3 class="cname"><a href="${d.url}" target="_blank" rel="noopener noreferrer">${esc(d.name)}
          <svg viewBox="0 0 24 24"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></a></h3>
        <span class="star">★ ${esc(d.stars)}</span>
      </div>
      <p class="cdesc">${esc(d.desc)}</p>
      <div class="fp"><b>财务BP 用途</b>${esc(d.fp)}</div>
      <div class="cfoot">
        <span class="badge b-${d.tier.toLowerCase()}">${TIERS[d.tier].label}</span>
        <span class="catp"><span class="dot" style="background:${c}"></span>${CATS[d.cat].name}</span>
        ${d.verify ? `<span class="vfy" title="原榜单链接失效，此处按名称匹配到最接近的仓库，但星数与原榜差距较大，可能并非同一项目，请自行确认">待核实</span>` : ""}
        ${d.tags.filter(t=>t!=="—").slice(0,2).map(t=>`<span class="tagx">${esc(t)}</span>`).join("")}
      </div>
    </article>`;
  }).join("");

  $("#empty").hidden = list.length>0;
  $("#shown").textContent = list.length;
}

document.getElementById("build").textContent = BUILD;
render();

/* ---------- nav highlight ---------- */
const navLinks = [...document.querySelectorAll("#nav a")];
const secs = ["top","scenes","list","method"].map(id=>document.getElementById(id));
const onScroll = ()=>{
  const y = window.scrollY + 140;
  let cur = 0;
  secs.forEach((s,i)=>{ if(s && s.offsetTop <= y) cur = i; });
  navLinks.forEach((a,i)=>a.classList.toggle("on", i===cur));
};
addEventListener("scroll", onScroll, {passive:true});
onScroll();
</script>
</body>
</html>
"""

out = (tpl.replace("__DATA__", data_json)
          .replace("__SCENES__", scenes_json)
          .replace("__TIERS__", tier_json)
          .replace("__CATS__", cat_json)
          .replace("__S__", str(counts["S"]))
          .replace("__A__", str(counts["A"]))
          .replace("__B__", str(counts["B"]))
          .replace("__BUILD__", "2025-11-30"))

pathlib.Path("index.html").write_text(out, encoding="utf-8")
print("ok, bytes:", len(out.encode()), "| S/A/B =", counts)
