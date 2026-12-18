# Runtian Miao 网站规格

**简体中文** | [English](WEBSITE_SPEC.md)

更新日期：2026-12-05。

## 网站与部署

- 网址：<https://rexy.levyquant.ai/>。自定义域名在仓库 Pages 设置和根目录 `CNAME` 文件中设定；Cloudflare 上 `levyquant.ai` 有一条仅 DNS（不走代理）的 CNAME 记录 `rexy` → `rexmiao.github.io`。GitHub 会把旧地址 <https://rexmiao.github.io/>（包括 `/pcr-market-watch/` 等项目页）重定向到新域名。`CNAME`、`_config.yml` 的 `url` 和 `keep_files` 须保持一致，否则部署可能清除自定义域名。
- 仓库：`Rexmiao/rexmiao.github.io`。
- 框架／主题：沿用现有 al-folio／Jekyll。
- 源码分支：`master`；生成的发布分支：`gh-pages`。
- 部署工作流：`.github/workflows/deploy.yml`。
- Ruby 环境使用 `3.2` 系列的最新补丁版本，使较新的 GitHub runner 镜像可以使用现有构建，而不依赖已停用的 `3.2.2` 二进制包。
- 构建前安装 ImageMagick，并验证三张响应式头像 WebP 文件均非空。即使缺少 `convert` 可执行文件，图片插件也可能报告成功，因此仅凭构建显示成功不足以确认图片生成正常。
- 编译后站点的链接检查工作流与部署使用相同的 Ruby `3.2` 系列、ImageMagick 前置依赖及响应式图片断言。重新构建前，必须检出触发该检查的部署所对应的准确源码 SHA。
- 保持启用 Prettier 检查。使用 Node.js `22`，通过 `npm ci --ignore-scripts` 安装已提交的 `package-lock.json` 中锁定的 Prettier `3.1.1` 和 `@shopify/prettier-plugin-liquid` `1.4.0`，不得在 CI 中升级格式化工具。发布前使用这些版本格式化修改过的 YAML、Markdown 及 Liquid 源文件。
- 源码链接检查依据 Jekyll 配置的 `include`、`exclude` 和输出集合选择 Markdown 与 HTML 文件，排除依赖目录和未发布的模板内容。`_projects/3_project.md` 的 Unsplash 跳转示例也通过 Jekyll 配置排除，而非仅为这一个文件设置跳过规则。检查所选文件中的 HTTP、HTTPS 外部链接，不得全局放行 HTTP 401 响应。
- 独立的编译后站点检查以 `_site/` 为明确的基准目录，离线验证生成后的内部路由。源码检查负责外部网址，编译后站点检查则在构建结果中解析本地链接。
- 主导航：About、News、Publications、Projects、CV。
- `deploy.yml` 只在 `assets/**`、HTML、JS、Liquid、Markdown 或 YAML 文件变化时运行。只改 `_sass/` 的提交不会触发部署，需要在同一次推送中包含会触发部署的文件（例如本规格）。
- 生产环境的 Sass 输出经过压缩，会删除 `calc()` 中 `+`、`-` 两侧的空格，导致浏览器丢弃该声明。`_sass/` 规则中使用固定长度，或不含加减运算的 `clamp()`／`max()`。
- 修改仓库文本只用显式 UTF-8 读写。Windows PowerShell 5.1 的 `Get-Content`／`Set-Content` 默认使用系统代码页（本机为 GBK），曾把页脚的 `©` 变成 `漏`，并弄乱 `_config.yml` 中的一个表情符号（由 c096af6 引入，2026-11-28 修复）。脚本修改后，检查文件中是否出现 UTF-8 文本被按 GBK 误读后的乱码。
- 页脚模板已输出 “© Copyright 年份 Runtian Miao.”，因此 `footer_text` 不再重复姓名，以 “Part of Lévy Quant.”（链接到 <https://levyquant.ai/>）开头，随后是 “Powered by …”。
- 有线上产品的项目页统一在状态行正下方使用同一种 `.project-launch` 面板：薄荷色主按钮、等宽字体主机名和小号次要链接；页眉标题保持纯文字。当前面板：Alpha Lab “Launch Research Lab”（alphalab）、PCR “Open the Live Dashboard”（option-chain-watcher）、交易系统 “Open the Order Desk and Terminal Demo”（trading）、波动率建模 “Open the Interactive Lab”（volatility）、日报 “Read the Lévy Quant Daily Briefing”（daily）、研究台 “Open the Research Desk”（research），域名均为 `levyquant.ai`。没有线上产品的项目（Trading Reflections、Quick Annotator、HistoQC）不放面板。
- 研究台 · 投研项目页（`/projects/research-desk/`，状态 Live，Quantitative Research，importance 5；2026-11-29 应用户要求新增）：主按钮链接 <https://research.levyquant.ai/>，次要链接为 `#equity` 一栏和公开仓库 `Rexmiao/equity-research`，并链接 `Rexmiao/research-desk` 源码。正文介绍两栏（AI 研究代理起草、公开前核对的定性笔记；根据公司申报写的财报与行业报告）和覆盖标的。只供阅读：不写评级、目标价、买卖指令，不说它向交易系统提供信号，保留“非投资建议”。总站有对应的“投研”栏（`levyquant.ai/#invest`）。
- 每个页面都有返回 Lévy Quant 主站 <https://levyquant.ai/> 的入口：页眉在五个主导航之后显示带边框的 “Lévy Quant ↗” 胶囊链接（`_includes/header.liquid` 中的 `.nav-hub`），它是外部链接而非第六个页面，手机折叠菜单中位于分隔线下方。独立的 Lévy 实验室页面在面包屑最前面加 “Lévy Quant”（`.crumb-hub`），页脚也有链接；修改这些页面后需重新发布 Hugging Face Space。

保留现有网址、托管方式及主题。网站完成构建与验证后，才能声称改动已发布。每次源码更新后，同时核查部署结果和实际线上页面。

波动率实验室另有 Hugging Face Static HTML 发布目标 `Rexymiao/levy-volatility-lab`。`.github/workflows/publish-huggingface.yml` 只打包明确列出的公开文件。Trusted Publisher 在该 Space 内设定，匹配仓库 `Rexmiao/rexmiao.github.io`、分支 `master` 和工作流 `publish-huggingface.yml`。GitHub Actions 运行时获得短期上传凭据。Static Space 使用预计算结果。两个实验室页面都用 `type="image/svg+xml"` 链接 Lévy Quant 图标 `labs/levy-volatility/assets/favicon.svg`（与总站 `levyquant-site/docs/assets/favicon.svg` 字节相同），Hugging Face 上的副本因此不显示 Hugging Face 笑脸；打包脚本原样复制该文件。个人网站本身仍用自己的 `assets/img/favicon.ico`（用户 2026-11-29 定）。现在优先用 `hf` 命令行直接发布 Space，不再依赖 GitHub 按钮（用户 2026-11-29 定）：先提交并推送实验室改动，再从该提交的干净工作区运行 `python -I -X utf8 .github/scripts/stage_huggingface_lab.py --revision <完整 SHA> <空目录>`，然后 `hf upload Rexymiao/levy-volatility-lab <目录> . --type space --commit-message "Publish volatility lab from <短 SHA>"`。先用 `hf auth whoami` 确认已登录；由用户本人登录，令牌不写入任何文件。上传后核对 <https://volatility.levyquant.ai/>。GitHub workflow 保留作备用。

公开演示链接使用 Hugging Face 上绑定到 Space 的 `levyquant.ai` 自定义域名：`Rexymiao/levy-volatility-lab` 对应 <https://volatility.levyquant.ai/>，`Rexymiao/alpha-trading-lab` 对应 <https://alphalab.levyquant.ai/>。用 `hf spaces list --author Rexymiao --expand runtime --format json` 确认每个域名均为 `"stage": "READY"` 后再在网站上引用。Hugging Face 项目页（`huggingface.co/spaces/...`）保持不变。显示文字一律写作“Lévy”；只有网址、路径、ID 和代码保留 ASCII `levy`。

## 内容基线

用户提供的 `Resume202611220310.docx` 是 Runtian Miao 的研究方向、教育经历、职业经历、技能、学术成果、同行评审、领导经历、大学服务及科研支持环境信息的来源。用户还提供了替换头像，保存在 `assets/img/runtian-miao.jpg`。

- 姓名：Runtian Miao。首页主标题：Rexy (Runtian) Miao。导航栏名称：Rexy Miao。
- 身份：宾夕法尼亚大学应用数学与计算科学博士候选人（Ph.D. Candidate, Applied Mathematics and Computational Science, University of Pennsylvania）。
- 首页邮箱链接：`rexmiao@sas.upenn.edu` 和 `miaoruntian1997@gmail.com`。
- Google Scholar ID：`A5aYtioAAAAJ`。
- ORCID：`0000-0002-2754-2630`。
- ResearchGate 个人资料设置：`Runtian_Miao2`。
- GitHub：`Rexmiao`。
- Hugging Face：`Rexymiao`，<https://huggingface.co/Rexymiao>，入口位于首页社交图标区。
- X：`@Rexy69492164`，<https://x.com/Rexy69492164>，由用户提供的截图确认。

首页采用量化研究作品集风格，深色网格首屏。主按钮 “Explore Quantitative Projects” 旁边依次链接 View CV、Publications、Projects、News。头像下方保留小尺寸社交图标和两个可点击的邮箱链接，邮箱文本用大写 `AT` 和 `DOT` 显示分隔符。首页各节顺序（用户 2026-11-29 定）：① **Selected Quantitative Projects**：项目卡片和 “Browse All Quantitative Projects”，首屏按钮跳到 `#selected-quantitative-projects`；② **Academic Research**：两段简介加一句校队田径和半程马拉松，后接加粗的 “Research Interests” 列表和 CV／论文链接；写明并链接导师：James C. Gee（PICSL 个人页），所在实验室 Penn Image Computing and Science Laboratory（PICSL about 页）；本科研究导师 Weihong Guo，现为凯斯西储大学应用数学系主任；硕士导师 Wojbor A. Woyczynski（他已于 2023 年去世，链接系里的纪念页）；做 Quick Annotator 时领导 CCIPD 的 Anant Madabhushi（链接他现在在 Emory 的实验室主页，旧 CCIPD 网址已跳转到改名后的中心）；另链接 AMCS、宾大、Quick Annotator、HistoQC 和 [WRDS 官方介绍页](https://research-it.wharton.upenn.edu/data/wrds/)；③ **Invited Peer Review**；④ **Selected Honors**：按年份倒序，只给核实过的官方页面加链接（MiraclePlus 写作 “formerly YC China” 并链接 YC、深创投、AACYF、写出全称的 MICCAI、宾大文理学院、NSF REU、SURES 用凯斯西储可持续发展办公室的学生研究页），InnoPioneers U35 和 TEDxSinanRoad 不加链接；MICCAI 是会议，没有影响因子，奖项来自其计算病理学 workshop；⑤ **Leadership**：Penn Quakers Venture Club 主席（公众号近 1 万订阅、约 6,000 人微信群）、校董会学生代表和 University Council 委员会（shared governance；参与 $6.6 billion Penn Connects 3.0 规划，数字取自宾大官方 PC3.0 Introduction 的总投资）、GAPSA 财务副主席（约 350 万美元预算、约 20 人团队）、Wharton China Finance Association 联合创始人；创业公司联合创始人属于 ventures，不算 leadership，不放首页；⑥ **Selected Publications**，最后是 **News**。首页正文和列表与项目卡片同宽（`_sass/_quant-home.scss` 覆盖全站 76ch 的正文宽度）。CV（`_data/cv.yml`）与此一致：Research Profile 末尾一行 “Research interests”，不再单独设栏；Education 只写日期不写城市（博士 2021 年 8 月至今、M.A. 2021–2024、M.S. 2016–2018、B.S. 2015–2018）；Honors and Awards（`#honors`）、Entrepreneurship and Ventures（`#ventures`：Aethorion AI，2024 年 9 月至 2026 年 1 月，不点名合作方但写明上市合作方约 50 亿人民币市值；Satori，2024 年 6 月至 2025 年 12 月，一行）和 Leadership and University Service（`#leadership`）写完整条目；WRDS 从 2026 年 6 月开始；General Information 列出学术和私人两个邮箱；时间表条目的机构名前不显示建筑图标。“Quantitative Research and Projects”（`#quant-projects`）依次列出 Trading System、Alpha Lab、PCR Market Watch、Lévy Volatility Lab、Research Desk、Daily Briefing（Trading System 2025 年至今、Alpha Lab 2023 年至今、PCR 2024 年至今、Volatility Lab 2018–2019，Research Desk 和 Daily Briefing 2025 年至今），最后是硕士研究。CV 是用户的自我介绍（用户 2026-11-29 定）：每个项目一句话写它给交易者和读者带来的价值，并链接线上站点，不写“不是原创研究”“不构成投资建议”之类说明，这些只留在项目页；不能暗示实盘或收益（Trading System 一句写明运行在 moomoo 模拟账户上）。CV 左侧目录是带 “On this page” 标签的卡片，当前栏目用薄荷色竖线标出。往年荣誉也写进 News（用户 2026-11-29 定），每项一条短讯，`date_label` 只写年份（只知道年份），`date` 仅用于排序，同一年内的先后为近似；TEDxSinanRoad（2024 年 12 月）与其他荣誉一致只显示 2024；NSF REU 和 SURES 一条按用户提供的月份显示 May 2018。校董会学生代表经历用一条总结新闻，日期栏显示 2021–2023（`_news/board-of-trustees-2021-2023.md`），用户选择总结而不逐次列会议；World Elite Leaders Alliance 一条写作 “Appointed a member”。CV 页顶部：`layer` 一行 “Runtian (Rexy) Miao”，标题 “Curriculum Vitae”（`heading` 字段，导航仍显示 “CV”），下面是 `cv_focus` 标签 Applied Mathematics、Computational Science、Biomedical AI、Quantitative Research。Entrepreneurship and Ventures 第一条为 “Founder, Lévy Quant”（2026 年至今，链接 levyquant.ai）。Technical Skills 增加 “AI and Developer Tools”（Claude Code、OpenAI Codex、Cursor、Grok；VS Code、Git 与 GitHub Actions、Hugging Face Spaces、Cloudflare）。文件为 `_news/honor-*.md`。论文页的海报一栏标题为 “Conference Presentations”。

个人站通过共享 Jekyll 主题统一深蓝和薄荷青配色、网格、页头、导航及卡片。独立 Lévy 实验室及数据方法页使用对应的界面和图表配色。默认深色，主题按钮依次切换深色、浅色和跟随系统。本域名下的 Jekyll 和实验室页面用 `quant-theme` 共用用户主动选择的主题，继承旧版明确选择的浅色或深色。CV 打印采用浅色纸面配色。

字体使用 IBM Plex Sans（正文）与 IBM Plex Mono（标签、日期、类型标记），在 `_includes/head.liquid` 中从 Google Fonts 加载，通过 `--global-sans-font` 和 `--global-mono-font` 设置；中文回退到系统中文字体。两个 Lévy 页面加载同一套字体。内容区宽度为 1080 像素（`_config.yml` 的 `max_width`），Projects 网格在该宽度下为三列。

标题、短副标题、按钮文字和卡片链接标题使用英文标题式大写（例如 Quantitative Research and Projects），较长的描述性句子保持句首大写。薄荷青只用于可点击元素和数据：首页身份行、页头层级标签和标语竖线改用浅色文字色，卡片顶边平时为中性色，悬停时才变青。标语（`_pages/about.md` 的 `research_focus`）为：Quantitative Trading, Volatility Modeling, Artificial Intelligence, Large Language Models, Neuroscience, and MRI Studies（用户 2026-11-29 定）。其下为较淡的 “Beyond research” 一行（front matter `beyond_research`），首字母大写：Varsity Track Runner · Half Marathon Runner · NASM Certified Personal Trainer（链接 nasm.org）。CV 的 “On this page” 目录每项带一个小 Font Awesome 图标，按 `_sass/_quant-site.scss` 中的锚点 slug 匹配；目录由浏览器生成，因此 `purgecss.config.js` 将 `toc-sidebar` 选择器列入 safelist，防止生产构建删掉这些规则。文章内图片不超过正文宽度（覆盖主题的 `90vw` 规则），只含图片的段落铺满内容列。

共享界面组件位于 `_sass/_quant-site.scss`。页头标题上方可显示等宽字体的层级标签：项目概览显示 `Project overview · <分类>`，资料页显示 `Project resource` 或其 `layer` 设置，交易复盘文章显示 `Trading reflection · Article`。项目卡片显示 front matter 中的 `status` 状态标签和 **Overview** 入口；资料链接按 `resources[].kind`（`demo`、`data`、`article`、`code`、`site`）显示 Demo、Data & method、Article、Code、Project page 类型标签。Trading Reflections 卡片通过 `latest_entries_from: trading_reflections` 自动链接最新一篇已发布复盘。Projects 页提供标签图例，手机端隐藏。首页卡片通过 `_pages/about.md` 的 `status` 和 `resource_kind` 使用同一套标签。首页邮箱只在用户名与 `AT …` 域名之间换行；手机端头像与联系方式并排，使项目卡片进入首屏。

`assets/js/quant-hero.js` 在 `.quant-hero` 和 `.post-header` 背后绘制装饰性画布。首页首屏下方的预留条带绘制固定随机种子的均值回复带跳跃模拟路径（标注 **Simulated Lévy–OU path**），底层是一组漂移点构成的 Vietoris–Rips 复形，距离阈值像过滤（filtration）一样周期变化。页头通过 `_layouts/page.liquid` 的 `data-backdrop` 选择图形：列表页（News、Publications、Projects、CV）显示旋转的线框环面，并高亮经线与纬线两条生成元；项目、资料与复盘页显示波动路径。脚本测量页头文字的右边界，只在其右侧绘制；副标题过长时，路径改为页头底边的细线。路径上的跳跃和单点尖峰会触发短暂的火花迸发、竖直闪光与扩散圆环，尖峰顶端带小光点；Rips 复形的顶点会闪烁，环面两条生成元上各有一个带拖尾的光点循环移动。暖色辅助色 `--global-spark-color` 只用于这些动画：多数跳跃火花、跳跃闪光、一条生成元上的光点和部分闪烁；路径周围还有随机闪烁的光点。首页标注带小块实底，路径不会遮挡文字。宽度低于 600 像素时页头不绘制。News、Projects、Publications 的页头副标题使用英文标题式大写。画布设为 `aria-hidden`，跟随主题切换，离屏或标签页隐藏时暂停，`prefers-reduced-motion` 时只绘制静态帧，打印时隐藏。卡片与首屏内容有简短的进场和悬停动效，减少动态效果时同样关闭。所有 Jekyll 页面提供 **Skip to content** 跳转链接，当前导航项带下划线标记，文章正文链接带下划线，两种主题的文字对比度均达到 WCAG AA。独立 Lévy 页面的面包屑以链接首页的 **Rexy Miao** 开头。

不得推断缺失的学位日期、毕业情况、稿件录用状态、个人科研资助归属或投资业绩。保留 2026 年 npj Dementia 稿件的审稿中状态，以及 ISFTD 2026 海报的已接受状态。Quick Annotator 的期刊文章与预印本应视为同一工作的不同版本。

## 新闻与社交动态

通过 `_pages/about.md` 及 `_config.yml` 的 announcements 设置启用首页 News 栏目。导航中的 News 打开 `/news/`，该页面列出已发布的新闻集合，并链接到已确认的 X 账号。

首篇网站更新动态为 `_news/website-update.md`，发文日期按用户的 America/New_York 时区设为 2026-11-25。文章说明实际完成的 CV、学术成果及量化项目作品集更新，并链接到对应页面。继续排除模板公告，不得编造发文日期或研究里程碑。后续在 `_news/` 添加有明确日期的真实动态。首页最多展示最近五条，`/news/` 列出全部动态。News 条目为带链接的简短段落（`inline: true`），不单独建页面。同一天有多项更新时拆成多条，日期相同、时间不同（时间晚的排在前）；2026-11-28 共四条：交易系统发布（状态行原样保留）、新域名、日报项目、交易复盘与应用更新。用户也可要求合成一条：2026-11-29 为一句话（`_news/updates-2026-11-29.md`），链接两篇新交易复盘、Research Desk 上线及 Lévy Quant 总站新栏目（用户 2026-11-29 定）。2026-11-30 在国债研究条目之外同样合成一条（`_news/updates-2026-11-30.md`）：两篇交易复盘、PCR Market Watch 事件日历、交易系统首个完整模拟交易时段（仅模拟交易）及 Research Desk 新简报。每条内容都须有当天的提交或版本发布为依据。已补入 CV 中 2018 至 2026 年的七条会议和报告记录，包括 CWRU SURES、瑞士病理学会年会、三次宾大 Pendergrass 研讨会及两次 ISFTD。2026 年 ISFTD 海报按会议议程及接收状态表述。仅核实到月份的条目使用 `date_label`，排序按月份处理。

2026-11-30 的美债与信用条件动态（`_news/treasury-credit-research-2026-11-30.md`）仅用一条符合现有英文惯例的简短 inline 新闻链接至 [Research Desk 研究正文](https://research.levyquant.ai/?note=us-rates-credit-2026-11-30)。两年期／十年期美债收益率、期限利差、高收益债信用利差及其对股市的条件性含义，以及可复用分析技能，均放在 Research Desk。个人主页只提供摘要入口，不复制全文，不放时点行情、私人持仓或交易指令。须待中英文最终研究稿审阅完成并验证正文已上线后，再发布这条 News。

News 于 2026 年 11 月 24 日记录 American Journal of Artificial Intelligence 的审稿人任命。任期至 2029 年 11 月 24 日，并链接至出版商公开审稿人名单。

ISFTD 2024 条目记录在阿姆斯特丹参会，并注明会议议程将用户列为 P159 海报报告人。2026 年 11 月 27 日的量化项目动态概述已验证的每日市场新闻邮件流程、期权持仓研究计划与本地原型，以及 Alpha Lab 的 beta 对照、本地五分钟回测和数据工作流页面。

## 受邀同行评审

首页突出显示各期刊名称、影响因子和 CV 记录的审稿次数，并链接到 `/cv/#peer-review`。36 次已完成审稿含修回轮次，稿件数量保留在 CV 中。另列为 _NeuroImage_ 完成的 1 次合作审稿及 _The Journal of Pathology: Clinical Research_ 审稿人库成员身份。保留稿件内容的保密性。所列影响因子为 2026 年发布的 Journal Citation Reports 的 2025 年数据，[公开表格](https://www.niic.nsc.ru/phocadownload/publications/2025/JCR_JournalImpactFactor_2026.pdf)按发布年份标注列名。

首页与 CV 的同行评审栏目使用相同的期刊或出版商官方链接。American Journal of Artificial Intelligence 的首页条目显示同行审稿人身份，CV 列出起止日期为 2026 年 11 月 24 日至 2029 年 11 月 24 日。News 动态记录任命期限。该条目暂不列审稿次数。

## 项目作品集

项目汇总页位于 `/projects/`，提供分类跳转与响应式项目卡片。卡片沿用项目名称原本的大小写，项目简介使用亮色和暗色主题各自的主要文字颜色。各项目拥有独立详情页及返回导航。

项目卡片链接至项目概览，并按 `resources` 设置显示常用资料的直达入口。面包屑依次显示 Projects、分类、项目和当前资料或文章，分类沿用已有锚点。Jekyll 子页用 `project_parent` 指定父项目，交易复盘文章从集合设置继承。独立的 Lévy 实验室和数据方法页提供同样层级的双语导航。

AI Education 是独立个人项目分类。首个项目 Little Chinese Adventurers（小小中文探险家）位于 `/projects/little-chinese-adventurers/`，公开源码仓库为 `Rexmiao/little-chinese-adventurers`，Windows EXE 放在 GitHub Releases，项目页同时链接 `SPEC.md`、`DESKTOP.md` 和 `BUILD.md`。游戏包含 24 个固定文稿的故事任务、拖放互动、三种可选离线配音，以及七个简单汉字的描写练习。AI 用于辅助开发和预先生成配音；不把游戏描述成自适应 AI，也不声称提供自动发音评分或笔迹识别。

项目页主按钮为 `Play in Browser`，链接到公开浏览器试玩 `https://rexymiao-little-chinese-adventurers.static.hf.space`，托管在个人公开 Hugging Face 静态 Space `Rexymiao/little-chinese-adventurers`；源码和 Windows 成品继续保留在 GitHub。Projects 卡片将 `Play Online`（demo）资源排在第一位，同时保留 Windows Download、Source Code、Product Specification 和 Build the EXE。浏览器试玩包含同一套固定故事任务、三种配音、拖放互动和写字小乐园，无需安装 EXE；加载游戏和语音时需要联网，本次不新增 PWA 离线缓存。进度保存在当前设备的当前浏览器中，与桌面版不自动同步；可用家长页面的 JSON 导出／导入转移备份。原有 Windows 成品及构建说明继续保留。

Projects 分类导航增加 `AI Education`，该分类说明为 "Independent personal projects for family learning and education."。新项目页设置 `independent_project: true`；`_includes/footer.liquid` 只在带此标记的页面省略 "Part of Lévy Quant" 归属文字，保留个人版权和托管信息。页眉原有的主站链接仍是普通导航入口。其他页面、项目分类、五个主导航、域名和部署流程保持原有规则。

| 项目                                           | 详情页                                  | 分类                  |
| ---------------------------------------------- | --------------------------------------- | --------------------- |
| PCR Market Watch                               | `/projects/pcr-market-watch/`           | Quantitative Research |
| Alpha Lab                                      | `/projects/alpha-lab/`                  | Quantitative Research |
| Volatility Modeling with Lévy and OU Processes | `/projects/volatility-modeling/`        | Quantitative Research |
| Trading Reflections                            | `/projects/trading-reflections/`        | Trading               |
| Quick Annotator                                | `/projects/quick-annotator/`            | Research Software     |
| HistoQC                                        | `/projects/histoqc/`                    | Research Software     |
| Little Chinese Adventurers                     | `/projects/little-chinese-adventurers/` | AI Education          |

Trading Reflections 是用户的个人交易复盘栏目。归档按日期倒序列出已发布的复盘，可点击标题看全文。文章页提供返回归档的链接，归档提供返回 `/projects/#trading` 的链接。用 `TRADING_REFLECTION_TEMPLATE.md` 写作，未确认草稿在仓库外的 `../.work/trading-reflections/` 内按 `YYYY-MM-DD-short-title.md` 保存。用户确认具体版本后，才在 `_trading_reflections/` 内准备 `published: true` 的文章文件。原始笔记与未确认稿不进入公开仓库；`published: false` 只能阻止网页展示，不能隐藏 GitHub 原文。站点构建排除模板、草稿和未来日期的条目。

首篇经用户确认的个人复盘是《一笔标普 500 Put 对冲的仓位复盘》，发布日为纽约时间 2026 年 11 月 26 日，链接为 `/projects/trading-reflections/2026-11-26-sp500-put-hedge/`。

语言规则（用户 2026-11-29 定）：所有网页默认英文，中文是第二选项。有中英文两种语言的页面，切换一律做成滑块：左端 **EN**，默认选中；右端 **中**，滑块在两端之间移动。适用于交易复盘（`.lang-switch`，保留两个 `button[data-set-lang]` 供发布工具使用）和 Lévy 实验室及数据方法页（`.language`，带 `data-lang` 和两个 `.language-option`）。每次新访问都先显示英文，不按浏览器语言切换。切到中文只在当前标签页有效：存在 `sessionStorage`（`reflection-lang`、`levy-lab-language`），刷新和站内跳转仍是中文，关掉标签页后回到英文。页面加载时清除以前留在 `localStorage` 的语言键。`?lang=zh` 直达链接可以打开中文，但不写入永久存储。开启减少动态效果时滑块不做动画。

交易复盘以英文为主。双语文章的 `title` 和 `description` 写英文，另加 `title_zh` 和 `description_zh`；正文分别放进 `<div class="reflection-body" data-lang="en|zh" markdown="1">`，中文块设为 `hidden`。页面在日期旁显示 **EN / 中** 语言滑块，同时切换正文、标题、摘要和标签页标题，并把选择存在 `sessionStorage` 的 `reflection-lang` 里，只在当前标签页有效。首篇文章现以英文标题 _Position Review of an S&P 500 Put Hedge_ 为主，保留用户原始中文全文。用户已于 2026-11-27 确认英文译文，按原样使用。以后的双语文章同样需要用户审阅英文后再发布。

本聊天专门维护 Trading Reflections，固定流程见 `bin/TRADING_REFLECTIONS.md`。在源码目录运行 `ruby bin/trading_reflections.rb new|check|prepare`，仅用 Ruby 标准库复用双语模板，不安装依赖、不调用 API。脚本以 UTF-8/LF 建稿，检查元数据、文件名与日期、占位符及双语容器，简洁输出文章链接与 SHA-256。用户明确确认后，`prepare` 用已审阅版本的哈希准备本地发布文件，拒绝覆盖；哈希只标识内容版本，不能替代用户批准。脚本不提交、不推送、不部署。日常建稿采用定向读取与轻量检查；真正发布时仍执行规定的格式、构建、链接、部署、线上归档与全文、头像及三种响应式资源检查。2026-11-28 的流程配置仅在本地完成，没有发布新文章。

`ruby bin/review_trading_reflections.rb draft.md [draft.md ...]` 使用已有 Kramdown 依赖生成离线双语图文预览。草稿图片保留未来发布时的 `/assets/img/trading-reflections/YYYY-MM-DD/` 路径，预览映射到草稿旁的私有 `YYYY-MM-DD-materials/assets/` 文件。批准后只复制经审阅的图片；原始工作簿、聊天截图、弃用版本和私有审计文件不进入发布内容。

交易复盘的公式用 LaTeX 排版：段内使用 Kramdown 的 `$$...$$`，显示公式的起止 `$$` 各占一行。本地预览使用私有 `.work/trading-reflections/.review-runtime/` 中校验哈希的 MathJax 3.2.0 SVG 缓存，按网站已有版本下载一次后离线加载。该私有运行库不进入发布素材；正式网页继续使用已有 MathJax 配置。公式、表格和图注须分别标明观察时间与合约到期日。

每个显示公式下补充双语直观解释，使用 `aside.reflection-intuition`。输入、影响和假设／限制分别用蓝、薄荷绿、琥珀色文字强调，并保留文字标签，避免只靠颜色理解。算例明确为假设，不能当作实际交易记录。共享组件样式与离线预览均提供解释块样式，并兼顾浅色和打印；发布批准的文章时同步发布其已批准样式依赖。

### 2026 年 11 月 28 日批准的复盘发布

用户已批准两篇标注 11 月 27 日的中英文笔记及其 17 张精选配图：

- `/projects/trading-reflections/2026-11-27-gex-max-pain-framework/`：多指数、多到期日和多观察时点框架，含有符号 GEX 与 Max Pain 公式、直观算例、GOOG 图表口径比较及已核验研究链接。
- `/projects/trading-reflections/2026-11-27-qqq-spy-0dte-execution/`：11 月 26 日晚计划与 11 月 27 日 QQQ／SPY 零日期权执行复盘，保留成交价格、下单时间、分批平仓及未扣费用的权利金收益。

配图按二进制原样保存在 `assets/img/trading-reflections/2026-11-27/`。英文图注明为标签本地化示意，中文原图作为数值依据；按批准保留合约张数，不发布聊天、原始 Excel、弃用图像版本和私有审计／运行库。方法稿每种语言各有四个公式直观解释块，执行稿每种语言各有一个。归档和项目卡片继续从原集合自动生成入口。发布沿用 `master` 至 `gh-pages` 的现有工作流，上线后核验公式、图片、语言切换、导航与头像资源。

发布外链检查中，原有首页 WRDS 根网址连续超时，现改用已核验可达的 WRDS 官方介绍页 `https://research-it.wharton.upenn.edu/data/wrds/`，检查规则不变。

手机线上核验发现长 MathJax 公式可能撑宽整页，交易复盘的显示公式现限制在自身 `mjx-container` 内横向滚动。由于 MathJax 元素在页面加载后才生成，使用仅包围该条样式且在压缩后保留的 PurgeCSS 注释，防止静态扫描删除必要规则。

Trading Reflections 正文统一使用最大 `60rem` 的左对齐阅读列：段落和列表填满该列，图片、图注与文字保持同一宽度。仅在复盘正文中覆盖通用 `76ch` 段落上限及按视口宽度显示图片的规则；原有表格与公式仍在自身容器内滚动。独立 `_sass/_trading-reflections.scss` 在 `quant-site` 之后导入。

### 2026 年 11 月 29 日批准的新复盘

用户批准《我怎么看这轮科技回调：底部判断与入场确认》的中英文版本，路由为 `/projects/trading-reflections/2026-11-29-market-bottom-confirmation/`，配四张原样 PNG（两图各中英文版），存于 `assets/img/trading-reflections/2026-11-29/`。开头注明观点起于 Mark Newton 11 月 24 日 TheStreet 访谈，随后区分作者理解、历史统计局限、入场确认与工具期限。行业图为 11 月 24 日美元 MTD 总回报截面；SPX 日收盘截至 11 月 27 日。英伟达第三季度正式 10-Q 尚未见提交的状态明确注明 11 月 29 日 09:12 ET 的 SEC 核查时点，并与已发布业绩新闻稿区分。图不画预测路径，只署名 `levyquant.ai`；研究快照和审阅素材保持私有。本次仅批准网站发布，X 仍须完整图文预览后另行确认。

用户同时批准《凯利公式：仓位的上限，不是目标》，路由为 `/projects/trading-reflections/2026-11-29-kelly-position-sizing/`，以公式为主，无配图，不写交易记录或收益。正文给出每个结论，说明每个符号，并配直观解释框；完整推导、算例和长表格放进可折叠的 `<details class="reflection-derivation" markdown="1">`（带 `<summary>` 标签），中英文结构一致。结尾是实战总结和七步定仓流程，每步给出公式和假设算例。本次仅批准网站发布，X 仍须完整图文预览后另行确认。

### 可复用的批准后发布程序

News 中指向个人站当前或旧域名的链接统一使用站内根相对路径；X 保留完整规范文章 URL。`bin/news_preflight.py` 在生成发布计划及写入公开文件前检查所选 News，Reflection 目标必须属于本次计划或 Git HEAD 中已发布的文章。Deploy site 先离线检查全部 News，Jekyll 构建后须在部署前确认本地目标存在且非空，并强制运行相关离线回归测试；纯脚本变更同样触发。保留外部源码链接与精确提交的编译后站内链接检查，不再把尚未部署的新文章线上地址作为发布前验证。只提交相关源码，保留其他改动及已确认的 X 回执。

日常发布入口为 `bin/TRADING_RELEASE_QUICKSTART.md`。在源码目录运行 `python bin/trading_release.py plan|publish|resume|verify`，自动识别草稿引用的精选图片、冻结经审阅内容的哈希、准备 UTF-8/LF 文章和原样二进制图片，只提交指定文件，核对 `master` 并等待准确源提交及生成提交对应的五项必要工作流。先用原生连接核验个人安装权限，再复用已配置、仅限该仓库的 CLI 凭据；不重新登录、不扩大授权、不强制推送、不修改全局 Git 设置。

私有状态和简洁报告支持中断续跑，避免重复提交和推送。只有工作流、HTTP／图片哈希和浏览器检查全部通过，才报告发布完成。通用浏览器脚本支持任意文章批次、无公式笔记、双语记忆、懒加载图片、明暗主题和手机溢出检查。复用已有工具及成功步骤，日常只读当前计划和必要失败详情；哈希仅标识内容，不能代替用户批准。

### X 动态（默认英文，已在本机连接）

用户确认账户为 `@Rexy69492164`，以后每篇默认一条英文摘要、配图及 `https://rexy.levyquant.ai/` 下的文章规范链接；另有语言要求时从其要求。每次发送前展示准确排版文案、全部图片及顺序、原文链接。一次批准可覆盖网站和完整 X 图文；文案、图片或顺序变化须重新审阅。新配图的品牌、署名和水印只用 `levyquant.ai`，不放个人姓名；历史已批准图片包原样保留。

GitHub 跟踪通用 `bin/trading_x_preview.mjs` 与 `bin/trading_x_images.py inspect|publish|reconcile`。预览及 inspect 离线生成／检查私有图文包，冻结图片顺序、字节数及哈希；发送须提供完整图文的明确批准哈希和已验证的网站发布状态。新文章先用网站 `plan --no-x` 发布并核验一次，再发送图文；已有文章复用原网站证据。正常发送复用 Windows Credential Manager 授权及自动刷新，不再开回调、不重复授权、不重复跑网站检查。客户端在实际上传前核验读取的图片字节与批准哈希。私有状态在 POST 前保存上传及发送进度；全局图片包哈希索引和发布锁防重复，已核验回执离线返回原帖链接，结果不确定时须对账。读回核对作者、展开后的准确正文及链接、照片数量和顺序。旧纯文字入口改为只读，新帖返回 `needs_image_packet`；`verify` 不发帖，旧计划不自动补发。X 失败与网站成功分别报告。

2026-11-29 已发送两条批准的英文帖，以及[中文 QQQ／SPY 三图帖](https://x.com/Rexy69492164/status/2126961670643683430)和[中文 GEX／Max Pain 两图帖](https://x.com/Rexy69492164/status/2126969362510729304)。两条带图帖均已读回核对附件顺序。私有草稿、图片、manifest 和回执保留在 checkout 外；只同步通用代码、测试和说明。

仅授权失效时使用 `bin/trading_x_auth.py prepare|listen|exchange` 重连，该助手不发帖。使用 public Native App、OAuth 2.0 PKCE，权限为 `tweet.read tweet.write users.read offline.access media.write`，无需 Client Secret。令牌、真实权限及可恢复的待授权 PKCE 状态只存 Windows Credential Manager。默认 `http://127.0.0.1:48731/callback`，备用端口 48737／48749／48757；用户确认已在 X Developer Console 保存，非 API 读回核验。先启动核验本机独占监听再打开授权页，保留其他占用端口的程序。本机与 X App 的 URI 必须完全一致；切换时 `reset-pending` 只清待授权状态，再对 prepare 和 listen／exchange 使用相同 `--redirect-uri`。待授权状态可跨进程恢复 24 小时，但新授权码仍须立即交换。代码、完整回调地址和密钥不得记录或落盘。历史 8766 回调仍可用于恢复。

完整命令、图片包 schema 及恢复步骤见 `bin/TRADING_RELEASE_QUICKSTART.md`。本地偏好及旧文案草拟保持兼容，哈希或文字计划均不能代替批准。工具不购买额度、不启用自动充值；服务细节需要时查询 [X 官方 OAuth 文档](https://docs.x.com/fundamentals/authentication/oauth-2-0/authorization-code)及 [API 价格](https://docs.x.com/x-api/getting-started/pricing)。

Lévy Quant Trading System（`/projects/levyquant-trading/`，归入 Trading，importance 0，状态 “New · Paper trading”）介绍开源仓库 `Rexmiao/levyquant-trading`（MIT，2026-11-28 公开）：在自己电脑上运行、连接 moomoo 模拟账户的美股交易后台，支持只提醒、确认后发送和全自动三种方式，使用者自设限额，止损为程序合成，并与券商逐单对账。状态行须原样保留：“Paper trading only. Live trading is not implemented. Early stage: most behavior is verified by offline tests, not yet on the real service.” 主要入口是订单台演示 <https://trading.levyquant.ai/>（静态 Space `Rexymiao/levyquant-trading`，由交易会话负责），GitHub 与中英文 README 为次要链接。演示须表述为：在浏览器中用虚构价格运行系统自身的订单规则，不是交易记录，不涉及券商、账户或行情数据；页面展示其截图（`assets/img/projects/levyquant-trading-order-desk.webp`）并链接到演示。不得声称收益、实盘、生产可用或托管交易，也不加 CI 徽章。首页卡片的资源链接为该演示。首页在 Alpha Lab 旁新增第四张卡片；卡片为四张时网格改为 2 × 2（`_sass/_quant-home.scss`）。项目页保持简短。启动面板链接英文 README 与安装说明（`#set-up`）以及中文 README。系统没有图形界面，因此用 `.terminal-shot` 区块展示 `python -m trading_system.demo` 的真实输出（已删减；模拟券商、生成数据），并如实标注。示例程序有变化时，在 Dropbox 以外重新克隆仓库后再生成。本站显示文字中品牌写作 **Lévy Quant**（两个词）；网址、域名和仓库名保留 ASCII `levyquant`。

Lévy Quant Daily Briefing（`/projects/levyquant-daily/`，状态 Pilot，归入 Quantitative Research，importance 4）链接到 <https://daily.levyquant.ai/> 和公开仓库 `Rexmiao/levyquant-digest`。页面须明确写出日报不是原创研究：内容由公开来源自动采集，经大语言模型（LLM）编辑和翻译。每日刊物自动生成并自动发送邮件；用户审核的是采集来源和编辑方法，因此不得写成每期发送前都经人工审核，来源与方法也不必写得太细。目的写作帮助读者了解前沿量化研究和影响市场的宏观新闻，以便做出更有依据的交易决策，并保留“不构成投资建议”的说明。不写订阅人数或业绩类说法。首期公开日报发布前不放入首页项目卡片。状态行下方有 `.project-launch` 面板（样式在 `_sass/_quant-site.scss`），提供直达日报网站的大按钮 **Read the Lévy Quant Daily Briefing**、等宽字体显示的域名和 **Browse past editions** 链接。项目主要入口是其独立网站时，复用这个面板。**How Each Edition Is Made** 下用 `{% include briefing-flow.liquid %}` 显示 SVG/SMIL 流程动画（精选来源 → LLM 节点 → EN／中文报纸 → 邮件扇出），数据粒子用薄荷色，投递火花用暖色。所有 `animateMotion` 的 `begin` 均 ≤ 0，避免粒子停在 SVG 原点；SVG 裁剪在自身范围内；内联脚本在离开屏幕、标签页隐藏或减少动态效果时暂停（减少动态效果时显示 1.1 秒处的静止画面）。SVG 的 `title` 为简短标签，图注作为描述。

PCR Market Watch 的主要入口是在线看板 <https://option-chain-watcher.levyquant.ai/>（Space `Rexymiao/pcr-market-watch`，域名自 2026-11-28 起为 READY；主机名须准确写作 `option-chain-watcher`）。首页卡片、Projects 卡片（kind 为 `demo`，排在第一个资源）和项目页启动面板都指向这里，GitHub 源码和最新 Release 作为次要链接。PCR Market Watch 另提供通往公开介绍页、个人源码仓库、最新 Release、默认英文 README／用户指南及独立中文 README 的链接。Alpha Lab 是正在开发的个人量化交易系统。首页简介链接到项目页，概述信号捕捉、人工交易决策、人工确认的半自动模拟执行和全自动模拟执行。项目页链接到公开项目仓库、Hugging Face 研究演示和 Training Guide。训练指南作为 Launch Research Lab 的一部分呈现，地址为 <https://alphalab.levyquant.ai/?view=guide>（Alpha Lab 0.12.9），在启动面板中作为次要链接，并在 “Training Guide” 小节中链接；原先独立的指南网站不再链接。回测收益按模拟结果表述，实盘成交或投资业绩需核实后才能加入。

`/projects/` 的 Alpha Lab 卡片保留数据工作流资料入口，并分别提供 **Launch Research Lab／进入研究平台**（<https://alphalab.levyquant.ai/>）和 **Hugging Face Project／Hugging Face 项目页**（<https://huggingface.co/spaces/Rexymiao/alpha-trading-lab>）两个直达链接。`/projects/alpha-lab/` 详情页同步提供并说明区别：独立网址直接打开研究界面，HF 项目页还提供 Space 文件与部署信息；它们指向同一套研究应用。

首页与 Alpha Lab 项目页均链接到 Data Sources & Research Workflow（`/projects/alpha-lab/data-workflow/`）。该页说明数据来源与验证状态、覆盖范围、复权、清洗、时点可用性和样本外对照。标普 500 put 对冲文章可在 Trading Reflections 查看。

研究笔记 `/projects/fractal-ema-backtest/`（`_projects/runtian-fractal-ema-backtest.md`，状态为 “Research note”）报告“三根K线分型加 EMA20/50/100 回调”入场规则的一年期 5 分钟离线回测，标的为 AAPL、MU、NVDA、QQQ、SPY、TSLA，盈亏比为 1.5、2、3、5。页面默认英文，沿用 Trading Reflections 的语言切换和按标签页保存的方式。`assets/js/fractal-ema-backtest.js` 读取 `assets/json/fractal-ema-backtest.json` 绘制累计 R 小图和数据表；该文件只含派生统计，不含行情K线。仓位按钮可把小图和数据表从 R 切换为每只标的各自的复利账户：读者输入每笔固定仓位，或每笔风险加仓位上限，脚本按每日账户净值（252 天、无风险利率为零）计算收益、最大回撤、波动率、夏普、索提诺和卡玛比率，并给出 0% 到 400% 之间期末资金最多的固定仓位。这些仍是回测数字，最佳仓位是用同一批数据拟合的。moomoo 策略、图表指标、参考引擎和运行脚本放在 `assets/code/fractal-ema-backtest/` 供下载。结果须表述为回测，说明 moomoo 策略尚未在客户端运行，不得写成账户业绩。

波动率建模项目新增独立的 [Lévy 波动率实验室](labs/levy-volatility/)，并提供模型源码、数据说明和中英文复现指南。该网页以美联储 H.10 美元兑日元日度汇率为基础开展新的实证实验，与项目页面中的硕士研究是两项工作。五期波动率代理、训练区间、比较基准及模拟假设均见实验室说明。实验室位于 `labs/levy-volatility/`，随现有 GitHub Pages 工作流发布。 波动率项目详情页的 Lévy Volatility Lab 小节提供直达 [Hugging Face 演示](https://volatility.levyquant.ai/) 的链接。

Projects 页卡片标出 Lévy Volatility Lab。首页的 Selected Quantitative Projects 小节将实验室与 PCR Market Watch、Alpha Lab 一同列为量化研究和交易工作流的项目实例，并提供项目详情及 Hugging Face 演示入口。

波动率项目详情页的导师姓名 Prof. Wojbor A. Woyczynski 链接到他的[波兰语维基百科条目](https://pl.wikipedia.org/wiki/Wojbor_A._Woyczy%C5%84ski)。

实验室在同一页面提供中英文[美股波动率对照](labs/levy-volatility/#equity-evaluation)，可选择 SPY、NVDA、JPM、AMD、QQQ、AVGO、MU、SNDK 或 NBIS、方差口径以及未来 1、5 或 22 个交易日。各视图列出可用的评估样本日期、相对训练期均值基准的 QLIKE 差值，以及以年化波动率百分点计的 RMSE。日线口径使用复权收盘到收盘的收益平方。分钟线口径用一分钟行情构造常规时段已实现方差，并加上隔夜收益平方。NBIS 的日线单独评估。SNDK 的两种口径与 NBIS 的分钟线口径显示样本不足。网页发布汇总结果，原始美股行情存于本地研究目录。

中英文[美股结果总结](labs/levy-volatility/#equity-findings)按数据口径和预测期限统计各标的的领先模型，并标明 Gamma–OU 同时优于 HAR 和 EWMA 的情形。汇总使用基准实验的完整精度分数，解读限于现有历史样本的点预测对照。

独立的[数据来源与清洗说明](labs/levy-volatility/data-methodology/)记录采集方式、时间范围、复权、缺失处理、常规交易时段与隔夜方差构造和质量筛选，并列出公开文件与汇率及美股输入快照的对应关系。实验室和波动率项目详情页均提供入口。

[美股逐标的清洗审计](labs/levy-volatility/data-methodology/#cleaning-audit)支持九个标的及日线、分钟线切换。按行情条数、采样区间数或交易日数列出各阶段的输入及有效观测，并展示缺少日线行情或收益端点、分钟方差质量检查未通过、早于研究起点的日期与原因。初始化及模型评估窗口单独说明。原始行情保存在本地研究项目。

审计页的可点击时间轴使用导出的 XNYS 交易日历、行情缺口与分钟线覆盖记录，随标的和数据频率切换。日期详情显示可用性、剔除原因和相关质量指标。有效、来源缺失、质量剔除、样本初始化、范围之外及休市日期分别标注。分钟线详情使用归档统计量，原始价格留在本地。

清洗时间轴按当前标的、频率和年份显示 12 个月的总览，各月的缺失与剔除天数沿用逐日日历状态。选择月份可打开对应日历。审计范围外的月份与有效范围内缺失和剔除均为零的月份分别标记。

实验室的中英文说明解释所选美股评分、QLIKE 最低次数、美股未来窗口平均方差和外汇窗口末端方差代理量。外汇扇形图说明参考报价、点预测、模拟分位数及固定拟合参数的解读。数据页说明各类行情为什么需要清洗，并链接 SHA-256 的官方定义及说明其文件核对用途。导航标签区分实验室首页、模型对比和总体结论位置。

只有标记为 `portfolio: runtian` 的项目条目才出现在 Projects 页面。不得将模板项目、示例论文及示例 CV 数据展示为 Runtian Miao 的成果。

## 权限与维护

优先使用原生 GitHub 连接器和已有的个人 GitHub App 安装。仓库选择权限仅限实际需要的特定个人仓库。账号的 `permissions.push` 不代表集成工具已经取得写入权限。如果实际写入返回 HTTP 403，在改变授权方式前，先核查 GitHub App 安装所选的仓库。

不得扩大为所有仓库访问权限，不默认发起宽泛的 OAuth 登录，也不得请求访问 `ftdc-picsl` 组织。不得在仓库中保存凭证或验证码。

内容、导航或部署行为发生变更时，同时更新本规格及其英文版本，保持对应来源链接和限制说明一致。

## CI 验收

- 最终源码提交使用锁定版本的 Prettier 检查，以及按 Jekyll 配置选择文件的 HTTP／HTTPS 源码链接检查，均成功完成。
- 该提交的部署构建成功完成，并生成三张头像 WebP 文件。
- 部署触发的编译后站点链接检查检出该部署的准确源码 SHA，使用 Ruby `3.2` 和 ImageMagick 成功重新构建该提交，并以 `_site/` 为基准目录离线检查本地生成的链接。
- 线上首页、News 页面和 PCR 项目页均可加载；五项主导航、首页新闻动态、已确认的 X 链接及中英文 README 链接均可用。
- 较早失败运行的邮件通知仅代表历史状态；判断当前状态时，以最新提交的 Actions 结果为准。

2026-11-25 的内容基线已通过生产 Jekyll 构建。部署结果保留在仓库的 Actions 历史中：<https://github.com/Rexmiao/rexmiao.github.io/actions/workflows/deploy.yml>。检查发布状态时，核对相应部署及实际线上站点。

### 显式长版 X 图文包

私有审阅包可为 X Premium 账户显式设置 `post_format: long`。普通帖仍按保守加权 280 字符检查，显式长帖使用 25,000；中文编号是准确正文的一部分，不会自动截断或拆成串帖。确认覆盖该正文、图片字节和顺序。读回必须核对 note_tweet/note_post 完整正文和链接实体，缺失全文时保持未核验；已有帖子 ID 的恢复不得重复 POST。[11 月 29 日 Newton 中文编号长帖](https://x.com/Rexy69492164/status/2127093434800324971)及两图已复用现有授权和网站证据发送，并核对完整正文、作者、原文链接及图片顺序。以后完整图文确认后直接调用图文发布命令，不重做未改动的预览、不重复检查网站、不重新 OAuth 授权；已确认回执直接返回原帖子链接，无需再次请求 X。私有图文包、图片和回执仍保留在源码仓库外。

### 11 月 30 日股票供给主题复盘

获审阅的双语文章路由为 `/projects/trading-reflections/2026-11-30-2027-equity-supply-and-market-path/`，记录作者对 2027 年发行、解禁资格、AI 开支与仓位的条件判断。融资预测、潜在可售持股和实际交易分开，二手研究明确归属，官方资料以 11 月 30 日核查为观察时点。六张获批 PNG 为三组中英文解释图：重设计的供给构成、口径与需求核对、条件事件日历，品牌均为 LÉVY QUANT / levyquant.ai。原参考截图与研究快照不发布，不声称新增实际成交。网站发布与另经完整图文确认的 X 包继续使用现有发布流程。

按线上审阅反馈，11 月 30 日供给主题文章的中英文五条仓位与修正规则均置于既有主题方框中；已确认的 X 正文、图片和顺序保持不变。

源码链接检查保留全部已发布文件覆盖与遇错失败标准；将同时请求数限制为四，并显式使用现有 contents 只读工作流令牌，避开固定版本 Action 的令牌输入命名问题，减少突发外链请求失败。不接受失败 HTTP 状态，也不跳过旧链接。

### 11 月 30 日马克斯主题复盘

获批双语文章 `/projects/trading-reflections/2026-11-30-howard-marks-ai-risk-and-uncertainty/` 以作者口吻解读马克斯有明确日期的 CNBC 访谈及橡树备忘录，区分报价、技术价值、商业回报与投资判断；全球 AI 相关债务发行与指数权重口径分开，融资与工具判断保留条件，不声称新增成交。四张获批 PNG 为三层问题与拟采用风险检查表的中英文版本，品牌为 LÉVY QUANT / levyquant.ai。原始研究笔记及回执留私有。先发布并核验文章与配图，再展示中文两图 X 完整预览；X 须用户另行确认后才可发送。

### 已批准的11月30日执行账与完整0DTE数学合并复盘

用户于2026-12-01确认合并双语文章，路径为 `/projects/trading-reflections/2026-11-30-options-execution-and-0dte-math/`。保留11月30日图示逐笔账本和交易总览图、两种资本分母、原策略0—7.4及全部数学对象、附录A原始BS两表和明确假设的复算。每语言24个显示公式，均紧接直观解释；三图顺序为交易总览、资金分母、首达统计。两项比率均非账户收益率，留仓不估浮盈；标的研究不是期权策略回测。作为一篇完整文章发布，不改旧稿或旧帖。网站使用 `--no-x`；上线核验后先展示新的中文全文/配图顺序/原文链接预览，再等待独立X批准。

### 12月1日News：11月30日期权合并复盘

首页及 `/news/` 的News动态今后只用英文。`_news/options-execution-and-0dte-math-2026-12-01.md` 保留原英文正文、日期和已上线文章的直接链接，删除中文对应段、`title_zh` 及多余语言标签，不新增语言界面或布局。摘要仍概括逐笔记录、两种资金口径、完整数学与首轮研究，不声称期权策略优势已经验证；保留旧News与文章内容。

### 12月2日News：12月1日到期分组期权复盘

新增 `_news/options-review-by-expiry-2026-12-02.md` 一条仅英文的inline News，直接链接 `/projects/trading-reflections/2026-12-01-options-review-by-expiry/`。摘要保留按到期日分组的完整账本、盈利与亏损、图示峰值净权利金成本；QQQ开盘时段0DTE Put波段仅作为作者有条件的研究重点，不声称策略已验证，不补造未记录的入场动机。保留首页和 `/news/` 现有布局、旧动态与文章；此动态与获批复盘一同或之后发布，本次不含X。 用户已明确确认$2–$3指每股期权权利金（标准每张约$200–$300），行权价另记。双语正文各保留四个展示公式/直观解释及两张配图，已确认逐笔数据与亏损均不变。

### 源码链接检查：有限HTTP重试修复

保留lychee-action v1.9.0并固定lychee0.14.0，维持原有检查语义。旧binary默认接受403是既有局限，本次不新增接受状态或忽略URL。其请求重试漏掉HTTP503，因此由必须执行的Python最终门控读取初次退出码，最多完整重扫三次，并发2、递增等待；初始结果缺失或持续非零都会使job失败。安装/检查action的fail:false仅把裁决交给最终门控，不放行持续错误。完整公开源码覆盖、404失败、超时40及token接线保留；编译后本地链接检查不变。原内容提交b3689c2e的正文/四图/英文News不变。

### 12月2日期权复盘：收益背后的风险与机会成本

获批双语文章 `/projects/trading-reflections/2026-12-02-two-667-call-trades-and-execution-quality/` 将完整图示QQQ逐笔总览放在最前，再比较两轮667 Call的资金使用、持仓风险、心理负担和机会成本。六张获批PNG为总览、明确的一分钟波动／Sharpe情景及两资金口径的中英版本；每语言保留九个显示公式及直观解释、十五行配对卖出账目。毛盈亏$41,140；峰值持仓买入成本$43,350、累计买入权利金$115,960，对应94.90%与35.48%，均非账户收益率。11:00前后接近80%的成本浮亏来自作者回忆，两条中间价格路径与约0.9／0.08的分钟Sharpe均为模型示例，不是实测历史Sharpe。新增仅英文inline News `_news/options-risk-and-opportunity-cost-2026-12-02.md` 直接链接本篇。网站发布核验后另展示中文X完整图文包，用户独立确认前不发X。

### 12月3日 QQQ 0DTE 复盘

双语文章 `/projects/trading-reflections/2026-12-03-qqq-0dte-focus-and-execution/` 记录11组 QQQ 0DTE 交易的买入成本、卖出收入与两种毛盈利率。完整中英文正文及对应 SVG 交易图使用标准 EN/中滑块，新访问默认英文，中文仅当前标签页有效；保留原已发布中文正文和配图。仅英文的 inline News 明确介绍双语文章，使用站内根相对链接，并同步显示在首页 News 及 `/news/`。本次双语修正不授权重发 X。

### 12月4日发布：后量子迁移的个人反思

发布获批 v2 双语个人反思 `/projects/trading-reflections/2026-12-03-pqc-migration-and-investment-evidence/`，保留12月3日信息核对时点。先写公司业务与订单／收入证据，最后写技术和政策背景；这是作者对近期信息的综合反思，事实保留官方引用，预算推演明确为条件判断。四张 PNG 为迁移工作图与投资证据链的中英文对应版本，品牌为 LÉVY QUANT/levyquant.ai。沿用默认英文、EN/中滑块和中文仅当前标签页有效的规则。仅英文 inline News `_news/pqc-migration-and-investment-evidence-2026-12-04.md` 使用实际发布日期和站内根相对文章链接，同步首页。此次批准涵盖网站及 News；X 仍需单独完整图文预览和确认。

## 12 月 4 日 QQQ 逐笔交易复盘

获批双语复盘 `/projects/trading-reflections/2026-12-04-qqq-profit-taking-and-adding/` 汇总 15 组交易及 38 条订单，逐组列出下单时间、合约张数、记录成交价和已实现毛盈亏。中英文各有 Fibonacci、QQQ 支撑、GOOGL 支撑、MACD 和账本五幅图。账本分别展示配对成本与回款及全记录现金流。英文 inline News `_news/qqq-profit-taking-and-adding-2026-12-04.md` 使用站内根相对路径，出现在首页和 News 页。

## 12 月 9 日发布：12 月 7 日 QQQ 0DTE 复盘

获批双语文章 `/projects/trading-reflections/2026-12-07-qqq-fomo-and-position-size/` 保留十组全部平仓的 QQQ 交易（买卖各1,200张）、ET汇总表时间，每语言四组公式及直观解释。交易日与到期日均为2026年12月7日。六张LÉVY QUANT PNG展示毛亏损$7,750、完整账本、峰值持仓买入成本$28,200及累计买入权利金$205,920，对应−27.48%及−3.76%，均非账户收益率。第二轮641 Put亏损$9,400；FOMO及市价买入评价来自作者反思，不推算滑点。仅英文 inline News `_news/qqq-fomo-and-position-size-2026-12-09.md` 以站内根相对路径链接文章，同步News和首页。沿用默认英文EN/中滑块及中文仅当前标签页有效的规则。另获确认的中文长帖含三张有序配图、社区介绍和文章正式链接，网站核验后复用授权只发送一次。

## 12 月 9 日发布流程维护

通用发布 worker 在文章、公式、图片及语言检查之外，自动核验获批计划明确选择的英文 News：桌面和手机宽度下，首页及 News 页均须出现唯一对应条目，使用站内根相对文章链接、只含英文且无页面横向溢出。预期仅从冻结并核对哈希的支持文件提取；未选择 News 的发布沿用既有行为。私有状态保存仅对临时 Windows 访问／共享占用作有限次原子替换重试，永久失败保留有效回执并继续报错。已跟踪 quickstart 说明只提交相关文件的原生 GitHub 传输、准确提交 `resume`、复用既有 X 授权和 confirmed 回执。本轮工具维护不改变文章、公开图片、News 内容，也不发送或重发 X。

## 12月9日发布：12月8日QQQ持仓时间与退出复盘

获批双语文章 `/projects/trading-reflections/2026-12-08-qqq-holding-time-and-exits/` 保留12月8日交易／到期日、8组全部平仓交易及19订单、买卖各900张、实际成交精度，每语5组公式及直观解释。图示09:34:42–12:03:56ET毛亏损31330美元，峰值未平仓买入成本45050、累计权利金130270，对应−69.54%／−24.05%，均非账户收益率。650Call的80.63%是相对买入权利金的已实现亏损，不是测得的最大回撤。中文完整记录PNG原样沿用用户确认版，并保留对应英文PNG，不加修订标签。仅英文inline News `_news/qqq-holding-time-and-exits-2026-12-09.md` 使用发布日期及站内根相对文章链接，同步首页和News。沿用默认英文EN/中及session中文规则。网站核验通过后仅展示中文X完整图文预览，另获确认才发送。

## 可复用交易记录组件与私有导图脚本

`assets/js/trade-record.js` 提供数据驱动的已平仓期权交易记录组件，支持分组／时间顺序视图、中英文session切换、账目校验和手机排版。`bin/render_trade_record.mjs` 将私有账本投影为独立预览及中英文PNG，使用已安装浏览器离线运行，保留成交价精度并拒绝覆盖旧文件；账号标识、原图路径和私有审计事件不嵌入页面。组件说明和发布quickstart记录具体版本确认、只提交相关文件的网站发布，以及既有X授权／verified状态／confirmed回执复用。维护不修改旧文章、图片、News或帖子，不重复检查线上网站，也不发送X。

## 12月9日五组交易复盘

发布已确认双语文章 `/projects/trading-reflections/2026-12-09-five-trades-loss-structure/`、对应中英文完整记录图，保留五组11条成交及每语三组公式和紧随的直观解释。成交精度和时间不改；AVGO买入时间未知，SPXW卖出约15:15ET。组合净报价口径毛亏损暂计2531.60美元、未扣费，累计买入成本54283.60不是账户本金或峰值成本；不推断账户盈亏、回撤、入场动机或未记录止损。本次不新增News。网站核验后仅发送另外获批的中文长帖／单图包，附LÉVY QUANT社区介绍及本篇canonical链接，复用已有授权及去重回执。

## 12月10日：政策与AI融资两篇独立复盘

获批双语文章 `/projects/trading-reflections/2026-12-10-fed-policy-cashflow-and-nvidia/`、`/projects/trading-reflections/2026-12-10-ai-demand-financing-and-delivery/` 分别保留政策、融资两条论点，顺序为先政策后融资。每篇每语五节、两张对应配图，共八图，品牌LÉVY QUANT/levyquant.ai。预测不写成政策承诺；英伟达区域云系统所有权框架不直接决定全部合同会计处理；担保上限、附条件算力承诺、残值担保、工程预算与资产退出不当作实际损失。Nscale已开始分阶段缩减施工，拟暂停与融资/复工时间仍属预期；融资篇最终私有版本为article-2-v2。两条仅英文inline News使用站内根相对文章链接，同步首页及News。其他已发布文章及源码改动保留。网站统一核验一次后，按政策、融资顺序发送获批中文长帖／各两图包，复用现有授权与精确hash，不重发旧帖。

## 12月11日：保留五组SPY/QQQ交易复盘

获批双语文章 `/projects/trading-reflections/2026-12-11-selected-spy-qqq-five-trades/` 保留每语五节、完整节选配对表、两式及直观解释，并原样复用确认的中文汇总图；英文正文与完整英文表格对应原图。范围为保留的五组130张买卖，累计买入26200美元、回款29240美元、毛盈利3040美元（未扣费），不代表全天或账户业绩；SPY700P第3轮仅含20张配对。SPY12/11到期、QQQ12/14到期，均于12/11ET交易。图示峰值持仓买入成本9160美元，33.19%/11.60%均为本图资金口径，不是账户收益、Sharpe或回撤。一条仅英文inline News用站内根相对文章链接，同步News和首页。仅发布已确认正文与原图并核验一次，随后展示独立中文长帖/单图/社区/本篇canonical链接预览；X仍待完整图文另行确认，本轮不得发送、重新授权或重发旧帖。

## 12月14日：QQQ/SPY退出与资金使用复盘

获批双语文章 `/projects/trading-reflections/2026-12-14-qqq-spy-exits-and-capital-use/` 保留完整中英文正文与逐笔表、公式及直观解释，并原样复用确认的中文原图。图示五组已完成交易共买入及卖出250张，累计买入权利金42950美元、卖出回款51430美元、毛盈利8480美元，未扣费用。QQQ 644 Put第一轮亏损1060美元，第二轮盈利1250美元，两轮合计仅+190美元。图示峰值持仓买入成本13600美元；62.35%峰值成本口径与19.74%累计权利金口径均非账户收益率，也不代表完整账户或全天交易。一条仅英文inline News使用站内根相对文章链接，同时出现在News和首页。关闭旧X钩子，发布并核验本次选定网站文件后，仅以保存的审阅哈希及已核验网站状态发送另行获批且未变动的中文X图文包；不得重新生成该包或重发旧帖。

## 12 月 15 日 SPXW 入场时机与对冲复盘

12 月 15 日双语复盘 `/projects/trading-reflections/2026-12-15-spxw-entry-timing-and-the-hedge/` 保留确认过的中文记录图及中英文逐笔表。13 组交易中有 11 组卖出平仓，另 2 组按到期价值估算。正文区分作者回忆的盘中回撤、实际成交和假设持有 6925 Put 至到期的结果。News 页和首页共用同一条英文站内链接。

## 期权账本和发布核验

后续期权复盘沿用 [Trading Reflections 发布指南](bin/TRADING_RELEASE_QUICKSTART.md)。原始账本和离线预览留在私有目录。逐笔核对分批卖出，区分卖出平仓与到期估算，并将线上中英文表格与已确认的账本逐项比对。图片随确认版本固定。核对 GitHub 提交的文件范围和校验值后，继续部署核验，包括中英文浏览器标签页的完整标题。发 X 时使用已确认的图文包和已有的网站核验结果。`receipt` 命令可离线读取已确认的链接。同步工具时不发送帖子。

## 12 月 15 日 Oracle 与市场复盘

[Oracle 复盘](/projects/trading-reflections/2026-12-15-oracle-backlog-and-the-cash-gap/) 将新增合同、转为收入和推算差额分开，并对照预付款与资本开支。[市场复盘](/projects/trading-reflections/2026-12-15-fed-expectations-ai-pricing-and-the-november-low/) 对比标普收盘低点、信用利差、OpenAI 定价和 Anthropic 估值。每篇各有中英文正文及每种语言两张图。首页和 News 共用一条含两篇站内直达链接的英文公告。

## 12 月 15 日纳指 100 和英伟达复盘

[死亡交叉与仓位复盘](/projects/trading-reflections/2026-12-15-nasdaq-death-cross-and-nvidia/) 单独发布，涵盖 25 次完整历史交叉、回撤门槛变化与英伟达的内控披露。中英文正文各配两张图。News 和首页共用一条英文公告，直接链接本篇。

## 12 月 17 日 SPY 和 SPX 复盘

[SPY 和 SPX 交易复盘](/projects/trading-reflections/2026-12-17-spy-spx-exits-and-expiration/) 保留确认过的完整记录图。中英文正文和逐笔表说明数量口径，区分七组平仓与一组 SPXW 到期估算，同时列出峰值与累计买入成本。News 和首页共用一条英文公告。
