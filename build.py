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
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="favicon.svg">
<style>
/* ============================================================
   Design System — ui-ux-pro-max-skill v2.0 (generated, not improvised)
   Query: "internal knowledge base reference directory finance analytics professional"
   Pattern : FAQ/Documentation Landing (search-first)
   Style   : Minimalism & Swiss Style — grid-based, high contrast, sans-serif
   Font    : Atkinson Hyperlegible (self-hosted, no CDN)
   Palette : neutral slate + link blue #2563EB
   Dials   : variance 5 / motion 3 / density 7 (subtle, standard)
   ============================================================ */
@font-face{
  font-family:"Atkinson Hyperlegible";
  src:url("assets/fonts/Atkinson-Regular.ttf") format("truetype");
  font-weight:400;font-style:normal;font-display:swap;
}
@font-face{
  font-family:"Atkinson Hyperlegible";
  src:url("assets/fonts/Atkinson-Bold.ttf") format("truetype");
  font-weight:700;font-style:normal;font-display:swap;
}
:root{
  /* semantic tokens — generated */
  --color-primary:#475569;
  --color-on-primary:#FFFFFF;
  --color-secondary:#64748B;
  --color-accent:#2563EB;
  --color-on-accent:#FFFFFF;
  --color-background:#F8FAFC;
  --color-foreground:#1E293B;
  --color-card:#FFFFFF;
  --color-muted:#EAEFF3;
  --color-muted-foreground:#475569;
  --color-border:#E2E8F0;
  --color-destructive:#DC2626;
  --color-ring:#475569;

  /* spacing scale — density 7 */
  --space-xs:4px; --space-sm:8px; --space-md:16px;
  --space-lg:24px; --space-xl:32px; --space-2xl:48px; --space-3xl:64px;

  /* local extensions for this document */
  --side:236px;
  --r:3px;
  --shadow:0 1px 2px rgba(30,41,59,.05),0 2px 8px -5px rgba(30,41,59,.12);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:var(--color-background);color:var(--color-foreground);
  font-family:"Atkinson Hyperlegible",-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased;
}
a{color:inherit}
button,input,select{font-family:inherit}
:focus-visible{outline:3px solid var(--color-ring);outline-offset:2px;border-radius:2px}
::selection{background:#dbeafe;color:#0f172a}

/* ---------- layout ---------- */
.app{display:flex;align-items:flex-start;min-height:100vh}

/* ---------- sidebar ---------- */
.side{
  width:var(--side);flex:0 0 var(--side);position:sticky;top:0;height:100vh;
  background:linear-gradient(180deg,#f8fafc 0%,#f1f5f9 100%);
  border-right:1px solid var(--color-border);
  display:flex;flex-direction:column;padding:0 0 var(--space-md);overflow-y:auto;
}
.side::-webkit-scrollbar{width:6px}
.side::-webkit-scrollbar-thumb{background:#cbd5e1;border-radius:3px}
.brand{
  padding:var(--space-lg);background:#1e293b;color:#f8fafc;
  border-bottom:3px solid var(--color-accent);
}
.brand .m{display:flex;align-items:center;gap:10px}
.brand svg{width:25px;height:25px;flex:none;color:#60a5fa}
.brand b{font-size:14.5px;font-weight:700;line-height:1.3;letter-spacing:-.01em}
.brand i{display:block;font-style:normal;font-size:11px;color:#94a3b8;margin-top:5px;letter-spacing:.05em}

.nav{padding:var(--space-md) var(--space-sm);background:var(--color-card);border-bottom:1px solid var(--color-border)}
.nav a{
  display:flex;align-items:center;gap:10px;min-height:44px;padding:8px 10px;border-radius:2px;
  color:var(--color-secondary);text-decoration:none;font-size:13.5px;transition:background .2s,color .2s;
}
.nav a:hover{background:var(--color-muted);color:var(--color-foreground)}
.nav a.on{background:#eff6ff;color:var(--color-accent);font-weight:700;box-shadow:inset 2px 0 0 var(--color-accent)}
.nav a .bar{width:3px;height:14px;border-radius:2px;background:currentColor;opacity:.45;flex:none}

.sgroup{
  padding:var(--space-md) var(--space-sm) var(--space-md);
  border-top:1px solid var(--color-border);border-left:3px solid var(--zone,#cbd5e1);
  background:var(--zone-bg,transparent);
}
.sgroup.z-tier{--zone:#2563eb;--zone-bg:linear-gradient(135deg,#eff6ff 0%,rgba(239,246,255,0) 70%)}
.sgroup.z-cat {--zone:#0f766e;--zone-bg:linear-gradient(135deg,#ecfdf5 0%,rgba(236,253,245,0) 70%)}
.sgroup .hd{display:flex;align-items:center;justify-content:space-between;padding:0 10px;margin-bottom:9px}
.sgroup h4{
  margin:0;font-size:11px;letter-spacing:.11em;text-transform:uppercase;
  color:var(--color-foreground);font-weight:700;
}
.sgroup .hint{
  font-size:10px;font-weight:700;color:var(--zone,#2563eb);
  background:var(--color-card);border:1px solid var(--zone,#2563eb);border-radius:2px;padding:1px 6px;letter-spacing:0;
}

/* 多选：方形复选框 */
.ck{
  display:flex;align-items:center;gap:10px;width:100%;min-height:42px;padding:6px 10px;
  margin-bottom:3px;background:var(--color-card);border:1px solid var(--color-border);
  border-radius:3px;cursor:pointer;color:var(--color-foreground);font-size:13px;
  text-align:left;transition:background .2s,border-color .2s,color .2s;
}
.ck:hover{background:var(--color-muted);border-color:#cbd5e1}
.ck .box{
  width:17px;height:17px;border:1.5px solid #94a3b8;border-radius:3px;flex:none;
  display:grid;place-items:center;background:#fff;transition:background .2s,border-color .2s;
}
.ck .box svg{width:12px;height:12px;stroke:#fff;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;opacity:0;transition:opacity .15s}
.ck[aria-checked="true"]{background:#eff6ff;border-color:#93c5fd;color:var(--color-accent);font-weight:700}
.ck[aria-checked="true"] .box{background:var(--color-accent);border-color:var(--color-accent)}
.ck[aria-checked="true"] .box svg{opacity:1}
.ck .c{margin-left:auto;font-size:11px;color:var(--color-secondary);font-variant-numeric:tabular-nums}
.clear{
  display:block;width:calc(100% - 20px);min-height:30px;margin:5px 10px 0;padding:4px 8px;
  font-size:11px;color:var(--color-secondary);background:none;
  border:1px dashed var(--color-border);border-radius:2px;cursor:pointer;transition:.18s;
}
.clear:hover{color:var(--color-accent);border-color:var(--color-accent);background:#eff6ff}
.clear[disabled]{opacity:.45;cursor:default}

/* 单选：圆形单选钮 */
.rd{
  display:flex;align-items:center;gap:10px;width:100%;min-height:36px;padding:5px 10px;
  margin-bottom:1px;background:none;border:1px solid transparent;border-radius:3px;
  cursor:pointer;color:var(--color-foreground);font-size:12.5px;text-align:left;
  transition:background .2s,color .2s;
}
.rd:hover{background:var(--color-muted)}
.rd .ring{
  width:16px;height:16px;border:1.5px solid #94a3b8;border-radius:50%;flex:none;
  display:grid;place-items:center;background:#fff;transition:border-color .2s;
}
.rd .ring::after{
  content:"";width:8px;height:8px;border-radius:50%;background:var(--color-accent);
  transform:scale(0);transition:transform .18s;
}
.rd[aria-checked="true"]{color:var(--color-accent);font-weight:700}
.rd[aria-checked="true"] .ring{border-color:var(--color-accent)}
.rd[aria-checked="true"] .ring::after{transform:scale(1)}
.rd .dot{width:7px;height:7px;border-radius:50%;flex:none}
.rd .c{margin-left:auto;font-size:11px;color:var(--color-secondary);font-variant-numeric:tabular-nums}

.filterToggle{display:none}
.sfoot{margin-top:auto;padding:var(--space-md) var(--space-lg) var(--space-lg);border-top:1px solid var(--color-border);font-size:11.5px;color:var(--color-secondary);line-height:1.65}
.sfoot a{color:var(--color-accent);text-decoration:none}
.sfoot a:hover{text-decoration:underline}

/* ---------- main ---------- */
main{flex:1;min-width:0;padding-bottom:var(--space-3xl)}

/* --- hero: documentation style --- */
/* hero: 与整页统一的淡蓝灰底色 */
.hero{
  position:relative;overflow:hidden;
  margin:0;
  padding:var(--space-3xl) var(--space-3xl) var(--space-xl);
  background:linear-gradient(180deg,#f8fafc 0%,#f1f5f9 100%);
  color:var(--color-foreground);border-bottom:1px solid var(--color-border);
}
.hero::after{
  content:"";position:absolute;right:-120px;top:-160px;width:440px;height:440px;
  border-radius:50%;background:radial-gradient(circle,rgba(37,99,235,.07) 0%,rgba(37,99,235,0) 70%);
  pointer-events:none;
}
.hero>*{position:relative;z-index:1}
.kicker{
  display:inline-flex;align-items:center;gap:9px;font-size:11px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--color-accent);font-weight:700;
}
.kicker .d{width:7px;height:7px;border-radius:50%;background:var(--color-accent);box-shadow:0 0 0 3px rgba(37,99,235,.14)}
h1{
  font-size:clamp(30px,3.6vw,44px);line-height:1.16;margin:14px 0 0;
  font-weight:700;letter-spacing:-.025em;max-width:800px;color:var(--color-foreground);
}
h1 em{font-style:normal;color:var(--color-primary)}
.lede{max-width:720px;color:var(--color-muted-foreground);font-size:15.5px;margin:14px 0 0;line-height:1.65}
.lede b{color:var(--color-foreground);font-weight:700}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin:var(--space-xl) 0 0}
.stat{
  flex:1 1 132px;min-width:132px;padding:14px 16px;
  background:#fff;border:1px solid var(--color-border);
  border-radius:var(--r);box-shadow:0 1px 2px rgba(30,41,59,.04);
}
.stat .v{font-size:30px;font-weight:700;line-height:1.05;letter-spacing:-.03em;color:var(--color-foreground);font-variant-numeric:tabular-nums}
.stat .k{font-size:11.5px;color:var(--color-secondary);margin-top:3px}
.stat.t-s .v{color:#0f766e}
.stat.t-a .v{color:#b45309}
.stat.t-b .v{color:var(--color-secondary)}

/* --- sections --- */
section{padding:var(--space-2xl) var(--space-3xl) 0}
.sec-head{
  display:flex;align-items:center;gap:12px;margin-bottom:10px;
  margin-left:calc(var(--space-3xl) * -1);margin-right:calc(var(--space-3xl) * -1);
  padding:14px var(--space-3xl);
  border-top:1px solid var(--color-border);border-left:4px solid var(--bandc,var(--color-accent));
  background:linear-gradient(90deg,var(--bandbg,rgba(37,99,235,.10)) 0%,rgba(248,250,252,.65) 55%,transparent 100%);
}
.sec-head.band-scenes{--bandc:#2563eb;--bandbg:rgba(37,99,235,.13)}
.sec-head.band-list{--bandc:#0f766e;--bandbg:rgba(15,118,110,.13)}
.sec-head.band-method{--bandc:#cbd5e1;--bandbg:rgba(148,163,184,.07);padding-top:9px;padding-bottom:9px}
.sec-head h2{font-size:19px;margin:0;font-weight:700;letter-spacing:-.01em;display:flex;align-items:center;gap:9px}
.sec-head h2 .bar{width:3px;height:16px;border-radius:2px;background:var(--bandc,var(--color-accent))}
.sec-head .tag{font-size:10.5px;color:var(--color-secondary);letter-spacing:.1em;text-transform:uppercase;font-weight:700}
.sec-note{color:var(--color-muted-foreground);font-size:13.5px;margin:5px 0 var(--space-lg);max-width:760px}

/* --- directory rows --- */
.dir{border:1px solid var(--color-border);border-radius:var(--r);overflow:hidden;background:var(--color-card)}
.drow{display:flex;border-bottom:1px solid var(--color-border);border-left:3px solid var(--c);transition:background .2s}
.drow:last-child{border-bottom:0}
.drow:hover{background:#fbfdff}
.drow .lbl{
  flex:0 0 222px;padding:12px 15px;border-right:1px solid var(--color-border);
  display:flex;gap:10px;align-items:flex-start;background:#fcfdfe;
}
.drow .lbl .ic{
  width:24px;height:24px;border-radius:2px;flex:none;display:grid;place-items:center;
  background:var(--c);margin-top:1px;color:#fff;
}
.drow .lbl .ic svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.drow .lbl b{display:block;font-size:13.5px;font-weight:700;line-height:1.4}
.drow .lbl i{display:block;font-style:normal;font-size:11.5px;color:var(--color-secondary);margin-top:1px;line-height:1.45}
.drow .items{padding:10px 15px;display:flex;flex-wrap:wrap;gap:5px;align-items:center}
.chip{
  font-size:11.5px;padding:4px 9px;border-radius:2px;cursor:pointer;
  background:var(--color-background);color:var(--color-foreground);border:1px solid var(--color-border);
  transition:background .18s,color .18s,border-color .18s;white-space:nowrap;
}
.chip:hover{background:var(--color-accent);color:#fff;border-color:var(--color-accent)}

/* --- search toolbar (pattern: search-first) --- */
.toolbar{
  position:sticky;top:0;z-index:30;margin:0 calc(var(--space-3xl) * -1) 0;
  padding:var(--space-md) var(--space-3xl);background:rgba(248,250,252,.95);
  backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);
  border-bottom:1px solid var(--color-border);
  transition:background .28s,border-color .28s,box-shadow .28s;
}
/* 吸顶淡蓝风格 */
.toolbar.stuck{
  background:linear-gradient(100deg,#dbeafe 0%,#e8f1ff 100%);
  border-bottom:2px solid #93c5fd;
  box-shadow:0 6px 18px -6px rgba(37,99,235,.28);
}
.toolbar.stuck .search input{
  background:#fff;border-color:#bfdbfe;color:#1e3a8a;
  box-shadow:0 2px 6px -2px rgba(30,64,175,.18);
}
.toolbar.stuck .search input::placeholder{color:#7c96c4}
.toolbar.stuck .search input:focus{border-color:#2563eb;box-shadow:0 0 0 3px rgba(37,99,235,.18)}
.toolbar.stuck .search svg{stroke:#1d4ed8}
.toolbar.stuck .sel{background:#fff;border-color:#bfdbfe;color:#1e3a8a}
.toolbar.stuck .sel:focus{border-color:#2563eb;box-shadow:0 0 0 3px rgba(37,99,235,.18)}
.toolbar.stuck .tcount{color:#1e40af}
.toolbar.stuck .tcount b{color:#1e3a8a}
.toolbar.stuck .hlBarBtn{background:#fff;border-color:#2563eb;color:#1d4ed8}
.toolbar.stuck .hlBarBtn[aria-pressed="true"]{background:#2563eb;border-color:#1d4ed8;color:#fff}
@media (prefers-reduced-motion:reduce){.toolbar{transition:none}}
.trow{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.search{flex:1 1 280px;min-width:200px;position:relative}
.search input{
  width:100%;min-height:44px;padding:9px 12px 9px 38px;font-size:14.5px;
  border:1px solid var(--color-border);border-radius:var(--r);background:var(--color-card);
  color:var(--color-foreground);outline:none;transition:border-color .2s,box-shadow .2s;
}
.search input::placeholder{color:var(--color-secondary)}
.search input:focus{border-color:var(--color-accent);box-shadow:0 0 0 3px rgba(37,99,235,.12)}
.search svg{position:absolute;left:13px;top:50%;transform:translateY(-50%);width:16px;height:16px;stroke:var(--color-secondary);fill:none;stroke-width:2}
.sel{
  min-height:44px;padding:8px 10px;border:1px solid var(--color-border);border-radius:var(--r);
  background:var(--color-card);color:var(--color-foreground);font-size:13.5px;cursor:pointer;outline:none;
}
.sel:focus{border-color:var(--color-accent);box-shadow:0 0 0 3px rgba(37,99,235,.12)}
.tcount{font-size:12.5px;color:var(--color-secondary);margin-left:auto;white-space:nowrap}
.tcount b{color:var(--color-foreground);font-variant-numeric:tabular-nums}

/* 顶栏关键词突出按钮：默认隐藏（桌面用侧栏），手机端显示 */
.hlBarBtn{
  display:none;align-items:center;gap:6px;min-height:44px;padding:8px 12px;
  background:#fff;border:1px solid #ea580c;border-radius:var(--r);
  color:#c2410c;font-size:13px;font-weight:700;cursor:pointer;white-space:nowrap;
  transition:background .2s,color .2s,border-color .2s;
}
.hlBarBtn svg{width:15px;height:15px;flex:none;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.hlBarBtn[aria-pressed="true"]{background:#ea580c;border-color:#c2410c;color:#fff}
.hlBarBtn:focus-visible{outline:3px solid var(--color-ring);outline-offset:2px}

/* --- cards --- */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:9px;margin-top:var(--space-md)}
.card{
  background:var(--color-card);border:1px solid var(--color-border);border-radius:var(--r);
  box-shadow:var(--shadow);padding:11px 13px 10px;display:flex;flex-direction:column;
  transition:box-shadow .22s,border-color .22s,transform .22s;
}
.card:hover{border-color:#cbd5e1;box-shadow:0 2px 4px rgba(30,41,59,.06),0 10px 24px -12px rgba(30,41,59,.25);transform:translateY(-1px)}
.card.flash{animation:flash 1.6s ease}
@keyframes flash{
  0%,100%{box-shadow:var(--shadow)}
  15%,55%{box-shadow:0 0 0 3px rgba(37,99,235,.4),0 8px 20px -8px rgba(30,41,59,.25)}
}
.ctop{display:flex;align-items:flex-start;gap:7px;margin-bottom:5px}
.cid{
  font-size:10.5px;color:var(--color-secondary);font-variant-numeric:tabular-nums;
  border:1px solid var(--color-border);border-radius:2px;padding:0 5px;margin-top:2px;line-height:1.7;flex:none;
}
.cname{font-size:15px;font-weight:700;line-height:1.38;margin:0;flex:1;word-break:break-word}
.cname a{text-decoration:none;color:var(--color-foreground);display:inline-flex;align-items:center;gap:4px}
.cname a:hover{color:var(--color-accent);text-decoration:underline;text-underline-offset:3px}
.cname a svg{width:12px;height:12px;stroke:currentColor;fill:none;stroke-width:2;opacity:.45;flex:none}
.cname a:hover svg{opacity:1}
.star{font-size:11px;color:var(--color-primary);font-weight:700;white-space:nowrap;flex:none;
  margin-top:2px;background:var(--color-muted);border-radius:2px;padding:1px 6px;line-height:1.7;font-variant-numeric:tabular-nums}
.cdesc{font-size:12.5px;color:var(--color-muted-foreground);margin:0 0 8px;line-height:1.5}
.fp{
  font-size:13px;line-height:1.6;color:var(--color-foreground);
  background:var(--color-background);border-left:3px solid var(--color-accent);
  padding:7px 10px;border-radius:0 2px 2px 0;margin:0 0 8px;
}
.fp b{display:block;font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--color-secondary);font-weight:700;margin-bottom:3px}
.cfoot{margin-top:auto;display:flex;flex-wrap:wrap;gap:4px;align-items:center}
.badge{font-size:10.5px;font-weight:700;padding:2px 8px;border-radius:2px;line-height:1.65}
.b-s{background:#e8f6ef;color:#0f7a54} .b-a{background:#fdf3e3;color:#a85c0a} .b-b{background:var(--color-muted);color:var(--color-primary)}
.catp{font-size:10.5px;color:var(--color-primary);background:var(--color-background);padding:2px 8px;border-radius:2px;
  border:1px solid var(--color-border);display:inline-flex;align-items:center;gap:4px;line-height:1.65}
.catp .dot{width:6px;height:6px;border-radius:50%;flex:none}
.tagx{font-size:10.5px;color:var(--color-primary);background:var(--color-card);padding:2px 8px;border-radius:2px;
  border:1px dashed #cbd5e1;line-height:1.65}
.vfy{font-size:10.5px;font-weight:700;padding:2px 8px;border-radius:2px;color:#a85c0a;
  background:#fdf3e3;border:1px solid #f0d5b0;cursor:help;line-height:1.65}

/* ---- 突出底色：深蓝=能力/工具，鲜明橙=财务场景/产出 ---- */
mark.hl{background:none;color:inherit;padding:0;border-radius:2px;
  box-decoration-break:clone;-webkit-box-decoration-break:clone;
  transition:background .25s,color .25s,box-shadow .25s;}
mark.hl-d{background:#1e3a8a;color:#fff;box-shadow:0 1px 2px rgba(30,58,138,.25);}
mark.hl-f{background:#c2410c;color:#fff;box-shadow:0 1px 2px rgba(194,65,12,.25);}
.on .cdesc mark.hl-d,.on .fp mark.hl-f{padding:0 3px}

/* 侧栏开关：鲜明橙色 */
.hlWrap{
  padding:var(--space-md) var(--space-sm) var(--space-md);
  background:linear-gradient(135deg,#fff7ed 0%,rgba(255,247,237,0) 75%);
  border-left:3px solid #ea580c;border-bottom:1px solid var(--color-border);
}
.hlToggle{
  display:flex;align-items:center;gap:10px;width:100%;min-height:48px;
  padding:9px 11px;background:#ea580c;border:1px solid #c2410c;border-radius:3px;
  cursor:pointer;color:#fff;font-size:13px;font-weight:700;text-align:left;
  box-shadow:0 2px 6px -2px rgba(234,88,12,.5);
  transition:background .2s,border-color .2s,box-shadow .2s;
}
.hlToggle:hover{background:#c2410c;box-shadow:0 3px 10px -2px rgba(194,65,12,.55)}
.hlToggle svg{width:18px;height:18px;flex:none;stroke:#fff;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.hlToggle .t{margin-left:auto;font-size:11px;font-weight:700;color:#fff;
  border:1px solid rgba(255,255,255,.65);border-radius:2px;padding:1px 7px;background:rgba(255,255,255,.15)}
.hlToggle[aria-pressed="true"]{background:#c2410c;border-color:#9a3412;box-shadow:inset 0 0 0 1px rgba(255,255,255,.2),0 3px 10px -2px rgba(194,65,12,.6)}
.hlToggle[aria-pressed="true"] .t{background:#fff;color:#c2410c;border-color:#fff}
.hlNote{margin:8px 2px 0;font-size:11px;color:#9a3412;line-height:1.6}
.hlNote .advice{display:inline-block;margin-top:4px;padding:2px 8px;color:#c2410c;
  font-weight:700;border:1px solid #ea580c;border-radius:2px;background:#fff}
.legend{
  display:none;margin:8px 2px 0;font-size:11px;color:var(--color-secondary);line-height:1.75;
}
.legend.on{display:block}
.legend b{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:middle}
.legend .d{background:#1e3a8a} .legend .f{background:#c2410c}
.empty{text-align:center;padding:64px 20px;color:var(--color-secondary)}
.empty b{display:block;font-size:15px;color:var(--color-foreground);margin-bottom:4px}

/* --- method：次要信息，刻意弱化 --- */
/* 口径区：折叠式次要信息，极弱化 */
section.quiet{padding-top:var(--space-lg);opacity:.72}
section.quiet .sec-head{margin-bottom:0}
.sec-head.band-method{--bandc:#e2e8f0;--bandbg:rgba(148,163,184,.04);padding-top:7px;padding-bottom:7px}
.sec-head.band-method h2{font-size:12px;color:#94a3b8;font-weight:700}
section.quiet .sec-note{display:none}
.method{background:transparent;border:0;border-left:2px solid #e2e8f0;border-radius:0;
  padding:6px 0 6px 14px;margin-top:8px}
.method h3{margin:0 0 2px;font-size:10.5px;font-weight:700;color:#94a3b8;display:flex;align-items:center;gap:6px}
.method h3 .no{width:15px;height:15px;border-radius:2px;background:#e2e8f0;color:#94a3b8;font-size:8px;display:grid;place-items:center;flex:none}
.method h3:not(:first-child){margin-top:10px}
.method p{margin:3px 0 0;font-size:9.5px;color:#94a3b8;line-height:1.55}
.method ul{margin:4px 0 0;padding-left:14px;font-size:9.5px;color:#94a3b8;line-height:1.55}
.method li{margin:1px 0}
.method code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:9px;background:#f1f5f9;padding:0 3px;border-radius:2px;color:#94a3b8}
.method a{color:#94a3b8!important}
.tlegend{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}
.tl{flex:1 1 200px;border:0;border-radius:0;padding:4px 8px;background:#f8fafc}
.tl .h{display:flex;align-items:center;gap:6px;font-size:10px;font-weight:700;color:#94a3b8}
.tl .h i{width:7px;height:7px;border-radius:2px;display:block;flex:none}
.tl p{font-size:9px;color:#94a3b8;margin:1px 0 0;line-height:1.45}

footer.mainfoot{margin:var(--space-2xl) var(--space-3xl) 0;padding-top:18px;border-top:1px solid var(--color-border);
  color:var(--color-secondary);font-size:12px;display:flex;flex-wrap:wrap;gap:6px 20px;justify-content:space-between}
footer.mainfoot a{color:var(--color-accent);text-decoration:none}
footer.mainfoot a:hover{text-decoration:underline}

/* --- motion: subtle per dial=3, with reduced-motion escape hatch --- */
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}
}

@media (max-width:1000px){
  :root{--side:0px}
  .app{display:block}
  .side{position:static;width:100%;height:auto;padding:0}
  .side .sfoot{display:none}
  .filterToggle{
    display:flex;align-items:center;justify-content:space-between;
    width:100%;min-height:44px;padding:9px var(--space-md);
    background:var(--color-card);border:0;border-bottom:1px solid var(--color-border);
    cursor:pointer;font-size:13.5px;font-weight:700;color:var(--color-foreground);text-align:left;
  }
  .filterToggle .fv{font-size:12px;color:var(--color-accent)}
  .filterToggle .chev{transition:transform .2s}
  .filterToggle[aria-expanded="true"] .chev{transform:rotate(180deg)}
  #filterPanel{display:none}
  #filterPanel.open{display:block}
  .nav{display:flex;gap:4px;overflow-x:auto;padding:10px var(--space-md);border-bottom:1px solid var(--color-border)}
  .nav a{white-space:nowrap}
  .brand{padding:var(--space-md)}
  .hero,section{padding-left:var(--space-lg);padding-right:var(--space-lg)}
  .sec-head{margin-left:calc(var(--space-lg) * -1);margin-right:calc(var(--space-lg) * -1);
    padding-left:var(--space-lg);padding-right:var(--space-lg)}
  .toolbar{margin:0 calc(var(--space-lg) * -1);padding:var(--space-md) var(--space-lg)}
  .hlBarBtn{display:inline-flex}
  .tcount{margin-left:0}
  footer.mainfoot{margin-left:var(--space-lg);margin-right:var(--space-lg)}
  .drow{flex-direction:column}
  .drow .lbl{flex:none;border-right:0;border-bottom:1px solid var(--color-border);padding:10px 14px}
  .drow .items{padding:9px 14px}
}
@media (max-width:620px){
  .grid{grid-template-columns:1fr}
  h1{font-size:26px}
  .hero{padding-top:var(--space-xl)}
  .stat{flex-basis:calc(50% - 4px);min-width:0}
  .method{padding:var(--space-lg)}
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
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M3 20h18"/><rect x="5" y="12" width="3.4" height="8" rx=".5"/>
        <rect x="10.3" y="8" width="3.4" height="12" rx=".5"/><rect x="15.6" y="4" width="3.4" height="16" rx=".5"/>
      </svg>
      <b>Finance BP<br>Skill Map</b>
    </div>
    <i>9 Domains · 90 Skills</i>
  </div>

  <nav class="nav" id="nav" aria-label="页面导航">
    <a href="#top" class="on"><span class="bar"></span>概览</a>
    <a href="#scenes"><span class="bar"></span>场景索引</a>
    <a href="#list"><span class="bar"></span>Skill 目录</a>
    <a href="#method"><span class="bar"></span>口径说明</a>
  </nav>

  <div class="hlWrap">
    <button class="hlToggle" id="hlToggle" type="button" aria-pressed="false">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 5 4 4"/><path d="M4 20h4L20 8a2.1 2.1 0 0 0-3-3L5 17v3z"/><path d="M13 7l4 4"/></svg>
      <span>关键词突出</span><span class="t" id="hlState">底色 - 关闭</span>
    </button>
    <div class="hlNote">开启后给关键词加底色，扫一眼就知道每个 Skill 是干什么的。<br><span class="advice">强烈建议开启</span></div>
    <div class="legend" id="hlLegend">
      <div><b class="d"></b>说明 · 能力 / 工具</div>
      <div><b class="f"></b>用途 · 财务场景 / 产出</div>
    </div>
  </div>

  <button class="filterToggle" id="filterToggle" type="button" aria-expanded="false" aria-controls="filterPanel">
    <span>筛选 · <span class="fv" id="filterSummary">全部 90 条</span></span>
    <svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>
  </button>
  <div id="filterPanel">
    <div class="sgroup z-tier">
      <div class="hd"><h4>相关性</h4><span class="hint">☑ 可多选</span></div>
      <div id="tiers" role="group" aria-label="相关性，可多选"></div>
      <button class="clear" id="clearTier" type="button" disabled>清除相关性筛选</button>
    </div>
    <div class="sgroup z-cat">
      <div class="hd"><h4>领域</h4><span class="hint">◉ 单选</span></div>
      <div id="cats" role="radiogroup" aria-label="领域，单选"></div>
    </div>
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
      <div class="stat"><div class="v n">90</div><div class="k">收录 Skill 总数</div></div>
      <div class="stat t-s"><div class="v n">__S__</div><div class="k">直接对口</div></div>
      <div class="stat t-a"><div class="v n">__A__</div><div class="k">强潜在</div></div>
      <div class="stat t-b"><div class="v n">__B__</div><div class="k">边缘 / 情景</div></div>
    </div>
  </header>

  <section id="scenes">
    <div class="sec-head band-scenes"><h2><span class="bar"></span>财务BP 场景索引</h2><span class="tag">Scene → Skill</span></div>
    <p class="sec-note">不按 GitHub 的领域分类看，而按财务BP 一年里真正要交的东西看。点击任一 Skill，下方目录会定位到对应卡片。</p>
    <div class="dir" id="dirbox"></div>
  </section>

  <section id="list" style="padding-top:34px">
    <div class="toolbar">
      <div class="trow">
        <div class="search">
          <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
          <input id="q" type="search" placeholder="搜索 Skill 名称、仓库、场景、说明…" autocomplete="off" aria-label="搜索 Skill">
        </div>
        <select class="sel" id="sort" aria-label="排序方式">
          <option value="rel">按相关性排序</option>
          <option value="star">按星数排序</option>
          <option value="cat">按领域排序</option>
          <option value="name">按名称排序</option>
        </select>
        <button class="hlBarBtn" id="hlBarBtn" type="button" aria-pressed="false" aria-label="关键词突出">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 5 4 4"/><path d="M4 20h4L20 8a2.1 2.1 0 0 0-3-3L5 17v3z"/><path d="M13 7l4 4"/></svg>
          关键词突出
        </button>
        <span class="tcount"><b id="shown">90</b> / 90 条</span>
      </div>
    </div>
    <div class="sec-head band-list" style="margin-top:18px"><h2><span class="bar"></span>Skill 目录</h2></div>
    <p class="sec-note">“财务BP 用途”栏为本文档的判断，不是原仓库的官方描述。</p>
    <div class="grid" id="grid"></div>
    <div class="empty" id="empty" hidden><b>没有匹配的结果</b>换个关键词，或放宽筛选条件。</div>
  </section>

  <section id="method" class="quiet">
    <div class="sec-head band-method"><h2><span class="bar"></span>筛选口径与使用建议</h2></div>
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
        <li><b>整批错误</b>：原 PDF 中 13 个条目挂在 <code>skills-directory/*</code> 名下，该组织实际只有 2 个无关仓库。真实仓库分散在个人账号，如 <code>csv-data-summarizer</code> 实为 <code>coffeefuelbump</code> 名下、<code>buffett-skills</code> 实为 <code>agi-now</code> 名下。</li>
        <li><b>作者名错</b>：<code>Anil-matcha/Auto-claude-code-research-in-sleep</code> 实为 <code>wanshuiyin</code> 名下；<code>joelhooks/cheat-on-content</code> 实为 <code>XBuilderLAB</code> 名下；<code>tobi/qmd-skill</code> 实为 <code>levineam</code> 名下。</li>
        <li><b>仓库已改名</b>：<code>calesthio/OpenMontage</code> → <code>OpenMontageInc/OpenMontage</code>；<code>K-Dense-AI/claude-scientific-skills</code> → <code>K-Dense-AI/scientific-agent-skills</code>（这也解释了 PDF 中两条并列的原因）。</li>
      </ul>

      <h3><span class="no">E</span>星数口径与三处存疑</h3>
      <p>页面星数<b>保留 PDF 原文口径</b>，未做实时校准。实测原榜单星数普遍低于当前真实值（例如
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

      <h3><span class="no">G</span>本页视觉规范来源</h3>
      <p>本页视觉按 <a href="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill" target="_blank" rel="noopener noreferrer" style="color:var(--color-accent)">ui-ux-pro-max-skill</a>
      生成的 Design System 实现：<b>Pattern</b> = FAQ/Documentation Landing（搜索优先），
      <b>Style</b> = Minimalism &amp; Swiss Style（网格、高对比、无衬线），
      <b>Font</b> = Atkinson Hyperlegible（自托管，为可读性设计），
      <b>Palette</b> = 中性灰 + 链接蓝 <code>#2563EB</code>，
      <b>Dials</b> = variance 5 / motion 3 / density 7。该 Skill 来自本清单 05 领域第 1 名，算是用它自己改造它推荐的页面。</p>
      <p>已按该 Skill 的交付清单核对：无 emoji 图标（全部 SVG）、可点击元素有 pointer 光标与可见焦点、
      hover 150–300ms、正文对比度 ≥ 4.5:1、尊重 <code>prefers-reduced-motion</code>、375/768/1024/1440 断点无横向滚动。</p>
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

/* Swiss Style palette: neutral grey + link blue, one hue per domain */
const COLOR = {
  "01":"#475569","02":"#2563EB","03":"#9d174d","04":"#0f766e","05":"#7c3aed",
  "06":"#b45309","07":"#0369a1","08":"#15803d","09":"#9333ea"
};
const SCENE_C = ["#475569","#2563EB","#0f766e","#b45309","#7c3aed","#9d174d","#0369a1","#475569"];

const $ = s => document.querySelector(s);
const state = { q:"", tiers:new Set(), cat:"", sort:"rel", hl:false };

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
const SCENE_ICON = i => `<svg viewBox="0 0 24 24" aria-hidden="true">${SCENE_PATHS[i%SCENE_PATHS.length]}</svg>`;

/* --- directory --- */
const dirbox = $("#dirbox");
SCENES.forEach((sc,i)=>{
  const c = SCENE_C[i % SCENE_C.length];
  const row = document.createElement("div");
  row.className = "drow";
  row.style.setProperty("--c", c);
  row.innerHTML = `
    <div class="lbl">
      <span class="ic">${SCENE_ICON(i)}</span>
      <span><b>${sc.t}</b><i>${sc.d}</i></span>
    </div>
    <div class="items">${sc.s.map(n=>`<button type="button" class="chip" data-name="${n.replace(/"/g,"&quot;")}">${n}</button>`).join("")}</div>`;
  dirbox.appendChild(row);
});

/* --- sidebar --- */
const tiersEl = $("#tiers");
const CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5L19 7"/></svg>';
const mkTier = (label,val,count,color) => {
  const b = document.createElement("button");
  b.className="ck"; b.type="button"; b.setAttribute("role","checkbox");
  b.setAttribute("aria-checked","false"); b.dataset.tier = val;
  b.innerHTML = `<span class="box">${CHECK}</span><span>${label}</span><span class="c">${count}</span>`;
  b.onclick = ()=>{
    state.tiers.has(val) ? state.tiers.delete(val) : state.tiers.add(val);
    render();
  };
  return b;
};
["S","A","B"].forEach(t=>tiersEl.appendChild(mkTier(TIERS[t].label, t, DATA.filter(x=>x.tier===t).length, TIERS[t].color)));
$("#clearTier").onclick = ()=>{ state.tiers.clear(); render(); };

const catsEl = $("#cats");
const mkCat = (val,label,count,color) => {
  const b = document.createElement("button");
  b.className="rd"; b.type="button"; b.setAttribute("role","radio");
  b.setAttribute("aria-checked","false"); b.dataset.cat = val;
  const mark = color ? `<span class="dot" style="background:${color}"></span>` : `<span class="dot" style="background:transparent;border:1px solid #94a3b8"></span>`;
  b.innerHTML = `<span class="ring"></span>${mark}<span>${label}</span><span class="c">${count}</span>`;
  b.onclick = ()=>{ state.cat = val; render(); };
  return b;
};
catsEl.appendChild(mkCat("", "全部领域", DATA.length, null));
Object.keys(CATS).forEach(k=>catsEl.appendChild(mkCat(k, CATS[k].name, DATA.filter(x=>x.cat===k).length, COLOR[k])));

$("#legend").innerHTML = ["S","A","B"].map(t=>`
  <div class="tl"><div class="h"><i style="background:${TIERS[t].color}"></i>${t} · ${TIERS[t].label}</div>
  <p>${TIERS[t].desc}</p></div>`).join("");

$("#q").addEventListener("input", e=>{ state.q = e.target.value.trim().toLowerCase(); render(); });
$("#sort").addEventListener("change", e=>{ state.sort = e.target.value; render(); });

dirbox.addEventListener("click", e=>{
  const chip = e.target.closest(".chip"); if(!chip) return;
  const name = chip.dataset.name;
  state.q=""; state.tiers.clear(); state.cat=""; $("#q").value=""; render();
  const card = [...document.querySelectorAll("article.card")].find(c=>c.dataset.name===name);
  if(card){
    card.scrollIntoView({behavior:"smooth",block:"center"});
    card.classList.remove("flash"); void card.offsetWidth; card.classList.add("flash");
    setTimeout(()=>card.classList.remove("flash"),1700);
  }
});

const esc = s => String(s).replace(/[&<>"]/g, m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[m]));
function starVal(s){
  if(!s) return -1;
  const m = String(s).replace(/[+＋]/g,"").trim().match(/^([\d.]+)\s*([kKmM])?$/);
  if(!m) return -1;
  let v = parseFloat(m[1]);
  if(m[2] && m[2].toLowerCase()==="k") v*=1000;
  if(m[2] && m[2].toLowerCase()==="m") v*=1e6;
  return v;
}
/* ---- 关键词表：说明=能力/工具（蓝），用途=财务场景/产出（绿） ---- */
const HL_D = [
  "PPTX","PowerPoint","PPT","HTML","PDF","CSV","Excel","DuckDB","dbt","AI","SEO","GEO","CRO",
  "MCP","MP4","Claude","Codex","Remotion","Slides","Agent","Prompt","Analytics","Campaign",
  "演示文稿","工作流","图表","动画","模板","布局","配色","字幕","文案","可编辑","可视化",
  "深度研究","市场分析","财务报告","交易","期权","估值","风险检查","策略审查","信息图",
  "research","review","revise","finalize","Markdown","Discovery","PRD","Roadmap","User Story",
  "Startup","VC","Whisper","转录","Landing Page","3D","组件","字体","视觉方向","社媒",
  "实验系统","选题","分镜","视频","口播","用户访谈","框架","长期","监控","结构化"
];
const HL_F = [
  "P&L","ROI","KPI","A/B","PPTX","HTML","CSV","PDF",
  "预算评审","预算答辩","经营分析会","经营分析","经营例会","董事会","管理层汇报","汇报",
  "月报","季度","预算","费用管控","费用","定价","毛利","立项","投委会","估值",
  "差异分析","口径","管理报表","报表","现金流","收入","成本","降本","税务","债务",
  "敏感性分析","假设","资本开支","竞品","归因","对账","稽核","审计","复盘","决策",
  "财务同事","财务材料","材料","财务BP","财务","业务方","管理层",
  "研究","长期价值","前沿","战略","框架","产品","用户","需求","文献","证据",
  "视频","培训","会议","管理报表","口径","版本","成本","价值"
];
const reEscape = x => x.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");
function buildRe(words){
  // 长词优先；ASCII 词加边界，避免把 Skills 里的 Skill 高亮
  const alts = words.slice().sort((a,b)=>b.length-a.length).map(w=>{
    const e = reEscape(w);
    return /^[A-Za-z0-9]/.test(w) && /[A-Za-z0-9]$/.test(w) ? "\\b"+e+"\\b" : e;
  });
  return new RegExp("("+alts.join("|")+")","gi");
}
const RE_D = buildRe(HL_D), RE_F = buildRe(HL_F);
function mark(text, re, cls){
  if(!state.hl) return esc(text);
  let out="", last=0, m;
  re.lastIndex=0;
  while((m=re.exec(text))){
    out += esc(text.slice(last,m.index));
    out += `<mark class="hl ${cls}">${esc(m[0])}</mark>`;
    last = m.index + m[0].length;
  }
  return out + esc(text.slice(last));
}

const TOrder = {S:0,A:1,B:2};
function sortList(a,b){
  if(state.sort==="star"){
    const d=starVal(b.stars)-starVal(a.stars); if(d) return d;
  } else if(state.sort==="name"){
    return a.name.localeCompare(b.name,"zh");
  } else if(state.sort==="cat"){
    if(a.cat!==b.cat) return a.cat.localeCompare(b.cat);
    if(TOrder[a.tier]!==TOrder[b.tier]) return TOrder[a.tier]-TOrder[b.tier];
    return a.id-b.id;
  } else {
    if(TOrder[a.tier]!==TOrder[b.tier]) return TOrder[a.tier]-TOrder[b.tier];
    if(a.cat!==b.cat) return a.cat.localeCompare(b.cat);
    return a.id-b.id;
  }
  return a.id-b.id;
}
function render(){
  const q = state.q;
  const list = DATA.filter(d=>{
    if(state.tiers.size && !state.tiers.has(d.tier)) return false;
    if(state.cat && d.cat!==state.cat) return false;
    if(!q) return true;
    return [d.name,d.repo,d.desc,d.fp,d.catname,d.stars,...d.tags].join(" ").toLowerCase().includes(q);
  }).sort(sortList);

  document.querySelectorAll(".ck").forEach(b=>b.setAttribute("aria-checked", state.tiers.has(b.dataset.tier)?"true":"false"));
  document.querySelectorAll(".rd").forEach(b=>b.setAttribute("aria-checked", b.dataset.cat===state.cat?"true":"false"));
  $("#clearTier").disabled = state.tiers.size===0;

  $("#grid").innerHTML = list.map(d=>{
    const c = COLOR[d.cat] || "#475569";
    return `
    <article class="card" data-name="${esc(d.name)}">
      <div class="ctop">
        <span class="cid">${d.cat}-${String(d.id).padStart(2,"0")}</span>
        <h3 class="cname"><a href="${d.url}" target="_blank" rel="noopener noreferrer">${esc(d.name)}
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7"/><path d="M9 7h8v8"/></svg></a></h3>
        <span class="star">★ ${esc(d.stars)}</span>
      </div>
      <p class="cdesc">${mark(d.desc, RE_D, "hl-d")}</p>
      <div class="fp"><b>财务BP 用途</b>${mark(d.fp, RE_F, "hl-f")}</div>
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
  updateFilterSummary();
}
document.getElementById("build").textContent = BUILD;
render();

/* 突出底色开关（侧栏 + 顶栏两个入口同步） */
function setHighlight(on){
  state.hl = on;
  $("#hlToggle").setAttribute("aria-pressed", on?"true":"false");
  $("#hlBarBtn").setAttribute("aria-pressed", on?"true":"false");
  $("#hlState").textContent = on?"底色 - 开启":"底色 - 关闭";
  $("#hlLegend").classList.toggle("on", on);
  document.body.classList.toggle("on", on);
  render();
}
$("#hlToggle").onclick = ()=> setHighlight(!state.hl);
$("#hlBarBtn").onclick = ()=> setHighlight(!state.hl);

/* mobile filter panel */
const ft = $("#filterToggle");
ft.onclick = ()=>{
  const open = ft.getAttribute("aria-expanded")==="true";
  ft.setAttribute("aria-expanded", open?"false":"true");
  $("#filterPanel").classList.toggle("open", !open);
};
function updateFilterSummary(){
  const parts=[];
  if(state.tiers.size) parts.push(["S","A","B"].filter(t=>state.tiers.has(t)).map(t=>TIERS[t].label).join("+"));
  if(state.cat) parts.push(CATS[state.cat].name);
  $("#filterSummary").textContent = parts.length ? parts.join(" · ") : "全部 90 条";
}

const navLinks = [...document.querySelectorAll("#nav a")];
const secs = ["top","scenes","list","method"].map(id=>document.getElementById(id));
const toolbar = document.querySelector(".toolbar");
const onScroll = ()=>{
  const y = window.scrollY + 140;
  let cur = 0; secs.forEach((s,i)=>{ if(s && s.offsetTop <= y) cur=i; });
  navLinks.forEach((a,i)=>a.classList.toggle("on", i===cur));
  const top = toolbar.getBoundingClientRect().top;
  toolbar.classList.toggle("stuck", top >= -2 && top <= 2);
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
