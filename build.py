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
 ("01","codex-ppt-skill","2.1k","harish-garg/codex-ppt-skill","https://github.com/harish-garg/codex-ppt-skill",
  "面向 Codex 的 HTML presentation deck / slide-style visual document Skill。",B,
  "偏“文档式幻灯片”，适合把一份分析报告直接排版成一页页的视觉文档。",
  ["分析报告视觉化"]),
 ("01","ppt-image-first","1.2k","liyupi/ppt-image-first","https://github.com/liyupi/ppt-image-first",
  "Image-first PPT 工作流，强调先做视觉资产再组装演示文稿。",B,
  "先定视觉资产再拼页面，适合品牌宣传、对外招商类材料，不太适合数字密集的财务汇报。",
  ["对外招商材料"]),
 ("01","PPT-Design-Skill","1.2k","skills-directory/PPT-Design-Skill","https://github.com/skills-directory/PPT-Design-Skill",
  "强调海量风格、布局控制、AI 图片生成和可编辑 PPTX 输出。",A,
  "风格库大，适合为不同业务线做差异化版式（To B 业务 vs 零售业务 的汇报风格本就不同）。",
  ["多业务线版式","可编辑 PPTX"]),

 # ---------------- 02 研报 / 深度研究 ----------------
 ("02","last30days-skill","39.6k","mvanhorn/last30days-skill","https://github.com/mvanhorn/last30days-skill",
  "从 Reddit、X 等近期讨论做研究，再把真实讨论综合成可用结论和 Prompt。",A,
  "做收入端判断时，需要“最近 30 天市场在聊什么”。可作为行业景气度、客户情绪的快速前置侦察。",
  ["行业景气快照","客户情绪侦察"]),
 ("02","academic-research-skills","30.2k","ai-research-skills/academic-research-skills","https://github.com/ai-research-skills/academic-research-skills",
  "完整学术研究链：research → write → review → revise → finalize。",A,
  "研究链条完整且自带 review/revise 环节，适合新业务可行性研究这种“结论要经得起追问”的长周期任务。",
  ["新业务可行性研究","行业深度报告"]),
 ("02","claude-scientific-skills","28k","K-Dense-AI/claude-scientific-skills","https://github.com/K-Dense-AI/claude-scientific-skills",
  "面向科研、分析和科学写作的大型 Claude Skills 集合。",B,
  "偏科研口径，财务BP 一般用不上，除非涉及研发费用资本化、专利估值等交叉场景。",
  ["研发费用分析（交叉）"]),
 ("02","scientific-agent-skills","28k","K-Dense-AI/claude-scientific-skills","https://github.com/K-Dense-AI/claude-scientific-skills",
  "研究、科学、工程、分析、金融和写作的一体化 Agent Skills。",A,
  "PDF 原文此处与上一条指向同一仓库，疑为原文重复/笔误，建议以仓库实际目录为准。其“金融+分析”模块对财务BP 有交叉价值。",
  ["跨领域分析","金融模块"]),
 ("02","humanizer","23.7k","blader/humanizer","https://github.com/blader/humanizer",
  "把 AI 味明显的文字改得更自然，适合文章和报告最后一轮润色。",S,
  "财务BP 的报告最怕“正确的废话”。用于分析结论、邮件、说明性文字的最后一轮润色，几乎零成本、见效快。",
  ["分析结论润色","邮件/说明文","汇报讲稿"]),
 ("02","Auto-claude-code-research-in-sleep","11.9k","Anil-matcha/Auto-claude-code-research-in-sleep","https://github.com/Anil-matcha/Auto-claude-code-research-in-sleep",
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
 ("03","geo-seo-claude","8.1k","eyaltoledano/geo-seo-claude","https://github.com/eyaltoledano/geo-seo-claude",
  "GEO / AI 搜索优化：可引用性、AI crawler、品牌权威、Schema 和平台优化。",B,
  "新兴预算科目（AI 搜索优化）的评估框架。若公司开始投这类费用，可用它判断钱花得是否有依据。",
  ["新兴营销科目评估"]),
 ("03","claude-ads","5.9k","AgriciDaniel/claude-ads","https://github.com/AgriciDaniel/claude-ads",
  "付费广告审计与优化 Skill，偏 Google/Meta 等广告分析。",S,
  "付费投放是典型“花得快、说不清”的费用。用它做广告账户审计，直接输出可对账的浪费点，是财务BP 介入市场费用的抓手。",
  ["广告费审计","投放浪费识别","市场费用稽核"]),
 ("03","cheat-on-content","3.9k","joelhooks/cheat-on-content","https://github.com/joelhooks/cheat-on-content",
  "把每一条内容当成可校准的增长实验，适合内容营销。",A,
  "“可校准的实验”思路可直接迁移到费用测试：小预算 A/B 投放→验证假设→再放量，替代一次性大额投放。",
  ["小步投放测试","预算放量决策"]),
 ("03","NotFair","2.8k","NotFairAI/NotFair","https://github.com/NotFairAI/NotFair",
  "SEO、GEO、Google Ads、Meta Ads 的开源 Claude Skills。",A,
  "覆盖多渠道广告，适合做跨平台投放的费用效率横向对比（同一笔预算在不同平台的边际产出）。",
  ["跨平台投放对比"]),
 ("03","aaron-marketing-skills","2.3k","aaron-he-zhu/aaron-marketing-skills","https://github.com/aaron-he-zhu/aaron-marketing-skills",
  "SEO、GEO、Creator Marketing、内容优化与 Campaign 框架。",B,
  "Campaign 框架可用于“一次活动花了多少、带来多少”的事后复盘模板。",
  ["活动费用复盘"]),
 ("03","seo-geo-claude-skills","2.1k","skills-directory/seo-geo-claude-skills","https://github.com/skills-directory/seo-geo-claude-skills",
  "20 个 SEO/GEO Skills，覆盖关键词、内容、技术审计和排名追踪。",B,
  "排名追踪可做长期趋势，但对财务BP 属边缘，除非负责整个市场部的 BP。",
  ["市场部 BP（边缘）"]),

 # ---------------- 04 Excel / 数据分析 ----------------
 ("04","finance-skills","3.3k","himself65/finance-skills","https://github.com/himself65/finance-skills",
  "虽偏金融，但是真实高热的数据分析 Skill 集合：市场数据、分析、交易与报告。",S,
  "被同时收录在 04 与 08 两个领域，说明它是“数据分析×金融”的交叉头部。其结构化数据分析与报告生成流程可直接用于经营分析。",
  ["经营数据分析","财务报告生成"]),
 ("04","claude-trading-skills","2k","trading-skills/claude-trading-skills","https://github.com/trading-skills/claude-trading-skills",
  "市场分析、策略审查、风险检查与交易研究工作流。",B,
  "交易导向强。可取的是“策略审查+风险检查”的双重校验结构，用于预算假设的压力测试。",
  ["假设压力测试"]),
 ("04","AlphaGBM/skills","1k","AlphaGBM/skills","https://github.com/AlphaGBM/skills",
  "基于真实数据的期权与市场智能 Skills。",B,
  "期权/Greeks 属衍生品范畴。仅当公司有套保、外汇期权业务时才有直接价值。",
  ["外汇/利率套保（情景）"]),
 ("04","Day1Global-Skills","928","Day1Global/Day1Global-Skills","https://github.com/Day1Global/Day1Global-Skills",
  "美股、宏观与加密市场研究 Skills。",A,
  "宏观模块对预算的“宏观假设”有用：汇率、利率、大宗价格、消费景气，都是预算模型的顶层输入。",
  ["宏观假设","汇率/利率预测"]),
 ("04","qmd-skill","689","tobi/qmd-skill","https://github.com/tobi/qmd-skill",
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
 ("04","csv-data-summarizer-claude-skill","404","skills-directory/csv-data-summarizer-claude-skill","https://github.com/skills-directory/csv-data-summarizer-claude-skill",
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
 ("05","scroll-world","4.6k","skills-directory/scroll-world","https://github.com/skills-directory/scroll-world",
  "高端 3D scroll-scrub Landing Page 与连续镜头式网页体验。",B,
  "对外品牌页用途，与财务分析无交集。",
  ["—"]),
 ("05","emilkowalski/skills","2.6k","emilkowalski/skills","https://github.com/emilkowalski/skills",
  "聚焦前端设计、动画、交互细节和产品界面质感。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","make-interfaces-feel-better","2k","skills-directory/make-interfaces-feel-better","https://github.com/skills-directory/make-interfaces-feel-better",
  "专门打磨交互手感、布局细节与界面完成度。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","designer-skills","1.6k","skills-directory/designer-skills","https://github.com/skills-directory/designer-skills",
  "设计 Agent Skills：视觉方向、UI 判断和产品设计输出。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("05","awesome-design-skills","1.3k","skills-directory/awesome-design-skills","https://github.com/skills-directory/awesome-design-skills",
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
 ("06","no-ai-slop","8k","skills-directory/no-ai-slop","https://github.com/skills-directory/no-ai-slop",
  "清理 20+ 种 AI 写作模式，同时尽量保留原作者声音。",A,
  "比 stop-slop 更强调“保留原声”，适合在润色管理层讲话稿时使用——不能把领导的口吻改掉。",
  ["讲话稿润色"]),
 ("06","cheat-on-content","3.9k","joelhooks/cheat-on-content","https://github.com/joelhooks/cheat-on-content",
  "把内容生产变成实验系统：选题、发布、反馈、迭代。",B,
  "与 03 重复收录。实验闭环思路可迁移到费用测试。",
  ["—"]),
 ("06","guizang-social-card-skill","3.3k","op7418/guizang-social-card-skill","https://github.com/op7418/guizang-social-card-skill",
  "小红书轮播图、微信长图和社交视觉卡片的专用 Skill。",A,
  "“长图”正是财务一页纸的最佳载体：月度经营简报、降本成果、预算规则说明，长图比 PPT 更易传播。",
  ["月度经营长图","降本成果宣导"]),
 ("06","social-media-skills","1.5k","skills-directory/social-media-skills",
  "https://github.com/skills-directory/social-media-skills",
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
  "https://github.com/trading-skills/claude-trading-skills",
  "交易研究、市场分析、策略复盘和风险检查。",B,
  "与 04 重复收录。",
  ["—"]),
 ("08","investorskills","1.5k","skills-directory/investorskills","https://github.com/skills-directory/investorskills",
  "把投资者筛选机会、风险仓位和不确定性判断做成结构化 Skills。",A,
  "“不确定性判断”正是财务BP 在投委会上最该提供的：不是给一个数，而是给一个区间和概率。",
  ["投资机会筛选","区间与概率"]),
 ("08","AlphaGBM/skills","1k","AlphaGBM/skills","https://github.com/AlphaGBM/skills",
  "真实数据驱动的期权与市场智能工作流。",B,
  "与 04 重复收录。",
  ["—"]),
 ("08","Day1Global-Skills","928","Day1Global/Day1Global-Skills","https://github.com/Day1Global/Day1Global-Skills",
  "美股、宏观和 Crypto 的研究 Skills。",A,
  "与 04 重复收录，宏观部分可支撑预算的宏观假设。",
  ["宏观假设"]),
 ("08","buffett-skills","641","skills-directory/buffett-skills","https://github.com/skills-directory/buffett-skills",
  "把巴菲特式企业与投资分析框架封装成 AI Skills。",A,
  "护城河、自由现金流、资本回报率的分析框架，适合做长期价值判断，也可用于内部业务线的“资本效率”评估。",
  ["护城河分析","资本回报率","自由现金流"]),
 ("08","serenity-skill","573","skills-directory/serenity-skill","https://github.com/skills-directory/serenity-skill",
  "把市场新闻和公司数据转成可检验投资论点、估值检查与 Buy-side Memo。",S,
  "“可检验的投资论点”+“Buy-side Memo”是投研与战投的交付标准，可直接套用到公司内部立项备忘录。",
  ["投资论点检验","估值检查","立项备忘录"]),
 ("08","openaccountant/skills","专业财务专项","openaccountant/skills","https://github.com/openaccountant/skills",
  "44 个财务 Skills：P&L、预算、税务准备、债务与财务报告。",S,
  "全场最直接对口的一个：P&L、预算、税务、债务、财务报告——这几乎是一份财务BP 的岗位说明书。建议作为首个落地对象。",
  ["P&L 分析","预算编制","税务准备","债务管理","财务报告"]),

 # ---------------- 09 AI 剪辑 / 视频 ----------------
 ("09","OpenMontage","59.7k","calesthio/OpenMontage","https://github.com/calesthio/OpenMontage",
  "当前这一类真正的头部：Agentic Video Production System，12 条生产 Pipeline、100+ 工具、700+ Skill/知识文件。",B,
  "财务BP 制作视频的场景有限，主要是培训、制度宣导、年会汇报。若集团有财务共享中心，可用于标准化培训。",
  ["财务培训视频"]),
 ("09","html-video","4.2k","remotion-dev/html-video","https://github.com/remotion-dev/html-video",
  "HTML/CSS + 数据直接生成真实 MP4，偏程序化视频生产。",B,
  "程序化生成意味可用数据驱动：把经营数据自动做成季度回顾短片，是它的想象空间。",
  ["数据驱动短视频"]),
 ("09","Generative-Media-Skills","3.9k","skills-directory/Generative-Media-Skills","https://github.com/skills-directory/Generative-Media-Skills",
  "图像/视频/音频多模态 Agent Skills，适合完整媒体生产链。",B,
  "与财务BP 关联弱。",
  ["—"]),
 ("09","ArcReel","3.8k","arc-reel/ArcReel","https://github.com/arc-reel/ArcReel",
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
 ("09","story-to-handdrawn-video","665","skills-directory/story-to-handdrawn-video","https://github.com/skills-directory/story-to-handdrawn-video",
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

items = []
for i, (cat, name, stars, repo, url, desc, tier, fp, tags) in enumerate(RAW, 1):
    items.append(dict(id=i, cat=cat, name=name, stars=stars, repo=repo, url=url,
                      desc=desc, tier=tier, fp=fp, tags=tags,
                      catname=CATS[cat][0]))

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
  --paper:#fbfaf7; --ink:#15202b; --ink2:#3a4855; --muted:#6a7787;
  --line:#e3ddd2; --line2:#efeae1; --card:#ffffff;
  --accent:#9a6b1f; --s:#1f6f4a; --a:#9a6b1f; --b:#6b7a8d;
  --shadow:0 1px 2px rgba(20,30,40,.04),0 8px 24px -12px rgba(20,30,40,.18);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0; background:var(--paper); color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Segoe UI",sans-serif;
  font-size:15px; line-height:1.65; -webkit-font-smoothing:antialiased;
}
.wrap{max-width:1180px;margin:0 auto;padding:0 28px}
a{color:inherit}
.num{font-variant-numeric:tabular-nums;font-feature-settings:"tnum"}

/* ---------- header ---------- */
header{
  border-bottom:1px solid var(--line);
  background:linear-gradient(180deg,#ffffff 0%,var(--paper) 100%);
  padding:56px 0 0;
}
.kicker{
  display:inline-flex;align-items:center;gap:8px;
  font-size:12px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--accent);font-weight:600;
}
.kicker::before{content:"";width:22px;height:1px;background:var(--accent);display:block}
h1{
  font-size:clamp(30px,4.4vw,50px);line-height:1.16;margin:18px 0 0;
  font-weight:700;letter-spacing:-.02em;
}
h1 em{font-style:normal;color:var(--accent)}
.lede{max-width:720px;color:var(--ink2);font-size:16.5px;margin:18px 0 0}
.lede b{color:var(--ink);font-weight:600}

.stats{display:flex;flex-wrap:wrap;gap:0;margin:38px 0 0;border-top:1px solid var(--line)}
.stat{flex:1 1 150px;padding:20px 22px 22px;border-right:1px solid var(--line)}
.stat:last-child{border-right:0}
.stat .v{font-size:32px;font-weight:700;line-height:1;letter-spacing:-.02em}
.stat .k{font-size:12.5px;color:var(--muted);margin-top:7px;letter-spacing:.02em}
.stat.s .v{color:var(--s)} .stat.a .v{color:var(--a)} .stat.b .v{color:var(--b)}

/* ---------- section ---------- */
section{padding:60px 0 0}
.sec-head{display:flex;align-items:baseline;gap:14px;margin-bottom:6px}
.sec-head h2{font-size:23px;margin:0;letter-spacing:-.01em;font-weight:700}
.sec-head .tag{font-size:11.5px;color:var(--muted);letter-spacing:.1em;text-transform:uppercase}
.sec-note{color:var(--muted);font-size:14px;margin:0 0 26px;max-width:760px}

/* ---------- scene matrix ---------- */
.scenes{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}
.scene{
  background:var(--card);border:1px solid var(--line);border-radius:3px;
  padding:20px 20px 18px;box-shadow:var(--shadow);
  transition:transform .18s ease,border-color .18s ease;
}
.scene:hover{transform:translateY(-2px);border-color:#cfc6b6}
.scene h3{margin:0;font-size:15.5px;font-weight:700;display:flex;align-items:center;gap:8px}
.scene h3::before{content:"";width:6px;height:6px;background:var(--accent);border-radius:50%;flex:none}
.scene p{margin:6px 0 14px;font-size:13px;color:var(--muted);line-height:1.55}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chip{
  font-size:11.5px;padding:3px 9px;border-radius:2px;
  background:#f2eee6;color:var(--ink2);border:1px solid #e6dfd2;
  cursor:pointer;transition:all .15s;line-height:1.5;
}
.chip:hover{background:var(--ink);color:#fff;border-color:var(--ink)}

/* ---------- controls ---------- */
.controls{
  position:sticky;top:0;z-index:40;background:rgba(251,250,247,.94);
  backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
  border-bottom:1px solid var(--line);padding:14px 0;margin-top:8px;
}
.ctrl-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.search{
  flex:1 1 240px;min-width:200px;position:relative;
}
.search input{
  width:100%;padding:9px 12px 9px 34px;font-size:14px;font-family:inherit;
  border:1px solid var(--line);border-radius:3px;background:#fff;color:var(--ink);
  outline:none;transition:border-color .15s,box-shadow .15s;
}
.search input:focus{border-color:var(--accent);box-shadow:0 0 0 3px rgba(154,107,31,.1)}
.search svg{position:absolute;left:11px;top:50%;transform:translateY(-50%);width:15px;height:15px;stroke:var(--muted);fill:none;stroke-width:2}
.filters{display:flex;flex-wrap:wrap;gap:6px}
.fbtn{
  font-family:inherit;font-size:13px;padding:7px 13px;cursor:pointer;
  border:1px solid var(--line);background:#fff;color:var(--ink2);border-radius:3px;
  transition:all .15s;line-height:1.4;
}
.fbtn:hover{border-color:#b9ad98;color:var(--ink)}
.fbtn[aria-pressed="true"]{background:var(--ink);color:#fff;border-color:var(--ink)}
.fbtn .c{opacity:.55;margin-left:5px;font-size:11.5px;font-variant-numeric:tabular-nums}
.fbtn[data-tier="S"][aria-pressed="true"]{background:var(--s);border-color:var(--s)}
.fbtn[data-tier="A"][aria-pressed="true"]{background:var(--a);border-color:var(--a)}
.fbtn[data-tier="B"][aria-pressed="true"]{background:var(--b);border-color:var(--b)}
.sel{
  font-family:inherit;font-size:13px;padding:7px 10px;border:1px solid var(--line);
  border-radius:3px;background:#fff;color:var(--ink2);cursor:pointer;outline:none;
}

/* ---------- cards ---------- */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:14px;margin-top:24px}
.card{
  background:var(--card);border:1px solid var(--line);border-radius:3px;
  padding:20px;box-shadow:var(--shadow);position:relative;
  display:flex;flex-direction:column;
  transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease;
}
.card:hover{transform:translateY(-2px);border-color:#cfc6b6;box-shadow:0 2px 4px rgba(20,30,40,.05),0 14px 32px -14px rgba(20,30,40,.24)}
.card-t{display:flex;align-items:flex-start;gap:10px;margin-bottom:8px}
.rank{
  font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums;
  border:1px solid var(--line);padding:1px 6px;border-radius:2px;flex:none;margin-top:3px;
}
.cname{font-size:16px;font-weight:700;line-height:1.35;margin:0;flex:1;letter-spacing:-.01em}
.cname a{text-decoration:none}
.cname a:hover{color:var(--accent);text-decoration:underline;text-underline-offset:3px}
.star{font-size:11.5px;color:var(--accent);font-weight:700;white-space:nowrap;flex:none;margin-top:4px;font-variant-numeric:tabular-nums}
.cdesc{font-size:13px;color:var(--ink2);margin:0 0 14px;line-height:1.6}
.fp{
  font-size:13px;line-height:1.62;color:var(--ink);
  background:#f7f4ee;border-left:2px solid var(--accent);
  padding:11px 13px;border-radius:0 2px 2px 0;margin:0 0 14px;
}
.fp b{display:block;font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:4px}
.cardfoot{margin-top:auto;display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding-top:2px}
.badge{
  font-size:11px;font-weight:700;padding:2px 8px;border-radius:2px;color:#fff;letter-spacing:.02em;
}
.b-s{background:var(--s)} .b-a{background:var(--a)} .b-b{background:var(--b)}
.cat-tag{font-size:11.5px;color:var(--muted);background:#f4f1ea;padding:2px 8px;border-radius:2px;border:1px solid #ece6da}
.usc{font-size:11.5px;color:var(--muted);padding:2px 8px;border-radius:2px;border:1px dashed #ded7c9}

.empty{text-align:center;padding:80px 20px;color:var(--muted)}
.empty b{display:block;font-size:17px;color:var(--ink);margin-bottom:6px}

/* ---------- method ---------- */
.method{background:#fff;border:1px solid var(--line);border-radius:3px;padding:30px 32px;margin-top:26px}
.method h3{margin:0 0 4px;font-size:15px;font-weight:700}
.method h3:not(:first-child){margin-top:26px}
.method p{margin:6px 0 0;font-size:13.5px;color:var(--ink2);line-height:1.7}
.method ul{margin:8px 0 0;padding-left:18px;font-size:13.5px;color:var(--ink2);line-height:1.75}
.method li{margin:3px 0}
.tier-legend{display:flex;flex-wrap:wrap;gap:22px;margin-top:14px}
.tl{flex:1 1 220px}
.tl .h{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:700}
.tl .h i{width:9px;height:9px;border-radius:2px;display:block}
.tl p{font-size:12.5px;color:var(--muted);margin:4px 0 0}

footer{border-top:1px solid var(--line);margin-top:70px;padding:30px 0 46px;color:var(--muted);font-size:12.5px}
footer .fr{display:flex;flex-wrap:wrap;gap:8px 22px;justify-content:space-between}
footer a{color:var(--ink2);text-decoration:none;border-bottom:1px solid var(--line)}
footer a:hover{border-color:var(--accent);color:var(--accent)}
.top{position:fixed;right:24px;bottom:24px;width:42px;height:42px;border-radius:50%;
  background:var(--ink);color:#fff;border:0;cursor:pointer;font-size:17px;display:grid;place-items:center;
  opacity:0;pointer-events:none;transition:opacity .2s;box-shadow:0 6px 20px rgba(0,0,0,.2);z-index:50}
.top.on{opacity:1;pointer-events:auto}

@media (max-width:720px){
  .wrap{padding:0 18px}
  header{padding-top:38px}
  .stat{flex-basis:50%;padding:16px 14px}
  .stat:nth-child(2n){border-right:0}
  .grid{grid-template-columns:1fr}
  .method{padding:22px 20px}
  section{padding-top:44px}
}
@media print{
  .controls,.top,.chip{display:none}
  .card{break-inside:avoid;box-shadow:none}
}
</style>
</head>
<body>

<header>
 <div class="wrap">
  <div class="kicker">Research Index · 2025 Snapshot</div>
  <h1>GitHub 各领域 Top Skills<br><em>× 财务BP 相关性地图</em></h1>
  <p class="lede">
   从 9 个领域的 90 个热门 Skill 中，筛出与财务BP 工作<b>直接相关</b>、<b>可能相关</b>与<b>潜在相关</b>的条目，
   并重新按财务BP 的真实交付场景（预算、经营分析、费用管控、定价、立项、汇报）组织。
   星数为原始榜单口径，未做实时校准。
  </p>
  <div class="stats">
    <div class="stat"><div class="v num">90</div><div class="k">收录 Skill 总数</div></div>
    <div class="stat s"><div class="v num">__S__</div><div class="k">直接对口 · 优先落地</div></div>
    <div class="stat a"><div class="v num">__A__</div><div class="k">强潜在 · 组合使用</div></div>
    <div class="stat b"><div class="v num">__B__</div><div class="k">边缘 · 情景适用</div></div>
  </div>
 </div>
</header>

<section>
 <div class="wrap">
  <div class="sec-head"><h2>财务BP 场景地图</h2><span class="tag">Scene → Skill</span></div>
  <p class="sec-note">不是按 GitHub 的领域分类看，而是按财务BP 一年里真正要交的东西看。点击任一 Skill 可在下方筛出它所在的卡片。</p>
  <div class="scenes" id="scenes"></div>
 </div>
</section>

<div class="controls">
 <div class="wrap">
  <div class="ctrl-row">
    <div class="search">
      <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
      <input id="q" type="search" placeholder="搜索 Skill 名称、仓库、场景、说明…" autocomplete="off">
    </div>
    <div class="filters" id="tiers"></div>
    <select class="sel" id="cat"><option value="">全部领域</option></select>
  </div>
 </div>
</div>

<section style="padding-top:26px">
 <div class="wrap">
  <div class="sec-head"><h2>Skill 清单</h2><span class="tag" id="shown"></span></div>
  <p class="sec-note">“财务BP 用途”栏为本文档的判断，不是原仓库的官方描述，落地前请以仓库实际内容为准。</p>
  <div class="grid" id="grid"></div>
  <div class="empty" id="empty" hidden><b>没有匹配的结果</b>换个关键词，或放宽筛选条件。</div>
 </div>
</section>

<section>
 <div class="wrap">
  <h2 style="font-size:23px;margin:0 0 6px;letter-spacing:-.01em">筛选口径与使用建议</h2>
  <p class="sec-note">说明这份清单是怎么来的，以及哪些值得先动手。</p>
  <div class="method">
    <h3>A. 分级标准</h3>
    <div class="tier-legend" id="legend"></div>

    <h3>B. 为什么很多“高分”Skill 被我判成 B</h3>
    <p>榜单热度衡量的是 GitHub 上的通用关注度，不等于岗位匹配度。设计类、视频类里有大量 30k+ 的项目，但财务BP 一年也用不到几次；
    反过来 <code>openaccountant/skills</code> 星数标为“专业财务专项”而非具体数字，却是全场最对口的一个。
    所以本表用 <b>tier（相关性）</b> 而不是 star 排序。</p>

    <h3>C. 建议的落地顺序</h3>
    <ul>
      <li><b>第一梯队（两周内可验证）</b>：<code>csv-data-summarizer</code> 处理业务方发来的脏表 → <code>duckdb-skills</code> 跑大明细关联 → <code>PPT Master</code> 出经营会材料。</li>
      <li><b>第二梯队（一个季度内做深）</b>：<code>openaccountant/skills</code> 对齐 P&amp;L 与预算口径；<code>dbt-agent-skills</code> 把指标定义写成可测试的模型；<code>Competitive Research Snapshot</code> 的 Fact/Inference/Assumption 三分法直接改成立项模板。</li>
      <li><b>第三梯队（按需取用）</b>：<code>serenity-skill</code>、<code>Deep Research — PsChina</code> 用于投委会前夜；<code>humanizer</code> / <code>stop-slop</code> 用于所有对外文本的最后一公里。</li>
    </ul>

    <h3>D. 三个已知的数据问题（原文如此，未作修改）</h3>
    <ul>
      <li>第 02 类中“claude-scientific-skills”与“scientific-agent-skills”指向<b>同一仓库</b>，疑为原文重复收录。</li>
      <li>“Marketing Skills — Corey Haines”与“marketingskills”链接相同，同样为重复条目。</li>
      <li>第 04 类标题为“Excel / 数据分析”，但入选条目几乎全是金融与交易类，实际的数据处理类 Skill（duckdb、dbt、csv）排在末位——说明该榜单按热度而非按领域纯度筛选。</li>
    </ul>

    <h3>E. 免责声明</h3>
    <p>本页面为个人整理与研究用途，与上述任何仓库作者无隶属关系，不构成对任何项目安全性、可用性或授权条款的背书。
    各仓库的开源许可证（MIT / Apache-2.0 / 商业限制等）请在使用前自行核对；星数为 PDF 快照时点数据，可能已变化。</p>
  </div>
 </div>
</section>

<footer>
 <div class="wrap fr">
   <div>数据源：<b>GitHub 各领域topSkills 1-9.pdf</b>（9 个领域 / 90 个条目）· 整理视角：财务BP</div>
   <div>生成于 <span id="build"></span> · <a href="#" id="repo">GitHub 仓库</a></div>
 </div>
</footer>

<button class="top" id="totop" aria-label="回到顶部">↑</button>

<script>
const DATA = __DATA__;
const SCENES = __SCENES__;
const TIERS = __TIERS__;
const CATS = __CATS__;
const BUILD = "__BUILD__";

const $ = s => document.querySelector(s);
const state = { q:"", tiers:new Set(), cat:"" };

/* scenes */
const sceneEl = $("#scenes");
SCENES.forEach(sc=>{
  const d = document.createElement("div");
  d.className = "scene";
  d.innerHTML = `<h3>${sc.t}</h3><p>${sc.d}</p><div class="chips">${
    sc.s.map(n=>`<span class="chip" data-q="${n.replace(/"/g,'&quot;')}">${n}</span>`).join("")
  }</div>`;
  sceneEl.appendChild(d);
});

/* tier filter buttons */
const tiersEl = $("#tiers");
const mkBtn = (label, val, count) => {
  const b = document.createElement("button");
  b.className="fbtn"; b.type="button"; b.setAttribute("aria-pressed","false");
  if(val) b.dataset.tier = val;
  b.innerHTML = `${label}<span class="c">${count}</span>`;
  b.onclick = ()=>{
    if(!val){ state.tiers.clear(); }
    else { state.tiers.has(val) ? state.tiers.delete(val) : state.tiers.add(val); }
    render();
  };
  return b;
};
tiersEl.appendChild(mkBtn("全部", "", DATA.length));
["S","A","B"].forEach(t=>{
  tiersEl.appendChild(mkBtn(TIERS[t].label, t, DATA.filter(x=>x.tier===t).length));
});

/* category select */
const catEl = $("#cat");
Object.keys(CATS).forEach(k=>{
  const o=document.createElement("option");
  o.value=k; o.textContent=`${k} · ${CATS[k].name}`;
  catEl.appendChild(o);
});
catEl.onchange = e => { state.cat = e.target.value; render(); };

/* legend */
$("#legend").innerHTML = ["S","A","B"].map(t=>`
  <div class="tl"><div class="h"><i style="background:${TIERS[t].color}"></i>${t} · ${TIERS[t].label}</div>
  <p>${TIERS[t].desc}</p></div>`).join("");

/* search */
$("#q").addEventListener("input", e=>{ state.q = e.target.value.trim().toLowerCase(); render(); });

/* chip click -> search that skill */
sceneEl.addEventListener("click", e=>{
  const c = e.target.closest(".chip"); if(!c) return;
  $("#q").value = c.dataset.q; state.q = c.dataset.q.toLowerCase();
  state.tiers.clear(); state.cat=""; catEl.value="";
  render();
  $("#grid").scrollIntoView({behavior:"smooth",block:"start"});
});

const esc = s => String(s).replace(/[&<>"]/g, m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[m]));

function render(){
  const q = state.q;
  const list = DATA.filter(d=>{
    if(state.tiers.size && !state.tiers.has(d.tier)) return false;
    if(state.cat && d.cat !== state.cat) return false;
    if(!q) return true;
    const hay = [d.name,d.repo,d.desc,d.fp,d.catname,...d.tags].join(" ").toLowerCase();
    return hay.includes(q);
  });

  document.querySelectorAll(".fbtn").forEach(b=>{
    const t=b.dataset.tier;
    b.setAttribute("aria-pressed", t ? state.tiers.has(t) : state.tiers.size===0 ? "true":"false");
  });

  $("#grid").innerHTML = list.map(d=>`
    <article class="card">
      <div class="card-t">
        <span class="rank">${d.cat}-${String(d.id).padStart(2,"0")}</span>
        <h3 class="cname"><a href="${d.url}" target="_blank" rel="noopener noreferrer">${esc(d.name)}</a></h3>
        <span class="star">★ ${esc(d.stars)}</span>
      </div>
      <p class="cdesc">${esc(d.desc)}</p>
      <div class="fp"><b>财务BP 用途</b>${esc(d.fp)}</div>
      <div class="cardfoot">
        <span class="badge b-${d.tier.toLowerCase()}">${TIERS[d.tier].label}</span>
        <span class="cat-tag">${d.cat} ${CATS[d.cat].name}</span>
        ${d.tags.filter(t=>t!=="—").slice(0,2).map(t=>`<span class="usc">${esc(t)}</span>`).join("")}
      </div>
    </article>`).join("");

  $("#empty").hidden = list.length>0;
  $("#shown").textContent = `${list.length} / ${DATA.length} 条`;
}

document.getElementById("build").textContent = BUILD;
render();

/* back to top */
const toTop = $("#totop");
addEventListener("scroll", ()=> toTop.classList.toggle("on", scrollY>700));
toTop.onclick = ()=> window.scrollTo({top:0,behavior:"smooth"});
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
