---
name: furniture-brand-guide
display_name: 家具品牌学习指南
display_name_en: Furniture Brand Guide
description: 面向全球室内设计师与家具设计师的家具品牌学习与调研工具，覆盖中国及海外市场品牌。当用户需要了解某个家具品牌的定位、风格、材质工艺、价格带、代表产品与目标客群，或需要横向对比多个家具品牌、按项目风格筛选可用品牌、追踪品牌新品与门店动态、制作品牌学习卡片或竞品速查表时，使用本技能。触发词包括：家具品牌、品牌调研、品牌档案、品牌对比、选品、品牌定位、竞品分析、设计师选品牌、了解XX品牌、furniture brand、brand research、brand comparison。
description_zh: 面向全球室内与家具设计师的品牌调研工具，覆盖国内外品牌，输出含官网推荐图、设计师谱系与近期动态的 14 维品牌档案。
description_en: Brand research and learning toolkit for interior and furniture designers worldwide, covering Chinese and international brands with 14-dimension profiles, homepage visuals, designer lineages and recent news.
version: 1.3.0
author: "efunie"
examples_zh:
  - "帮我查一下 Minotti 的品牌定位、代表作和价格带"
  - "对比 B&B Italia、Poliform、Minotti 的设计风格和适用空间"
  - "侘寂风客厅预算 5 万，推荐几个合适的家具品牌"
examples_en:
  - "Tell me about Minotti: positioning, signature pieces and price range"
  - "Compare B&B Italia, Poliform and Minotti in style and suitable spaces"
  - "Which furniture brands fit a wabi-sabi living room under ¥50,000?"
agent_created: true
---

# 家具品牌学习指南

## 用途

把零散的品牌信息整理成结构统一、可核验、可直接用于设计决策的品牌知识。服务对象是全球室内设计师与家具设计师，覆盖中国本土与海外市场品牌。输出重点不是百科罗列，而是「这个品牌能怎么用、什么时候别用」。

## 任务路由

识别用户意图后，按对应路径执行：

| 意图 | 典型问法 | 输出 |
|---|---|---|
| A. 单品牌认知 | "源氏木语是什么定位？"、"Tell me about Minotti"、"帮我了解 HAY" | 单品牌档案卡（.md + .html 视觉版） |
| B. 多品牌对比 | "对比 A、B、C 三家"、"Compare Carl Hansen and HAY" | 对比矩阵 + 关键差异结论（.md + .html 视觉版） |
| C. 按项目选品牌 | "侘寂风客厅有哪些品牌可选"、"预算 3 万选什么牌子" | 选型清单（首选 / 备选 / 不推荐 + 排除理由，.md + .html 视觉版） |
| D. 品牌动态追踪 | "XX 最近出了什么新品/新店" | 动态简报（带时间范围，.md + .html 视觉版） |

意图不明确时，默认走 A，并在结尾补一句可继续做对比或选型。输出语言跟随用户提问语言。

## 核心工作流

### 1. 明确范围
确认品牌名、用途（学习 / 方案选型 / 竞品分析）、以及是否有约束条件（风格、材质、预算、空间类型、地域/市场）。用户未指定地域时，中国与海外品牌一并纳入候选，不默认偏向单一市场。用户未给其他约束时按通用设计师视角处理，不反复追问。

### 2. 检索信息
遵循 `references/research-workflow.md` 的信息源优先级与可信度分级。优先查品牌官网与官方渠道，再用行业媒体与可信零售渠道交叉验证。品牌名可能重名或跨品类时，先确认是家具品牌再继续。

### 2c. 选型筛选（任务 C 专用）
按 `references/brand-index.md` 的「选型筛选」四步依次收窄：风格 → 价位档 → 品类与空间 → 地域与交付。候选池顺序为已归档卡片 → 分类索引 → 联网补充。输出按模板 C 分「首选 / 备选 / 不推荐」，**每个品牌都要写匹配理由或排除理由**，不允许只凭风格印象直接列品牌名。预算须注明币种与地区；地区适配存疑时标「待核验」。

### 3. 套用档案结构
按 `references/brand-profile-schema.md` 的 14 维字段组织信息，其中第 12 维「设计师谱系」须分列**代表性设计师**与**近年设计师**，有个人网站的附经核验的链接。字段允许留空，但**不允许编造填充**。输出模板见 `references/output-templates.md`，空白可复制卡片见 `assets/brand-card-template.md`，全球品牌分类索引见 `references/brand-index.md`。

### 3b. 附官网首页推荐图
抓取品牌官网首页首屏主推图，保存至卡片同级的 `brand-archive/images/{品牌名}-home-{YYYY-MM-DD}.jpg`（扩展名按实际格式），在卡片顶部用同级相对路径 `images/...` 引用。图片下方注明：来源页面 URL、**图片直链**、抓取日期、「图片版权归品牌所有，仅供设计学习参考」。若官网有地区版本，优先取与用户语言匹配的官网首页；抓不到时写「官网首页推荐图未获取」并说明原因，不用无关图片顶替。

### 3c. 双格式输出（Markdown + HTML）
四类输出一律同时给出两份内容一致的产物：`.md` 是结构化事实源，`.html` 是可直接打开、分享、打印的视觉版。
- 单品牌卡：按 `assets/brand-card.html` 的视觉体系生成；本机若存在 `scripts/md_to_html.py`，先写好 md 再运行 `python scripts/md_to_html.py --card "{文件名}"` 由 md 直接渲染，保证两份内容一致。
- 对比矩阵 / 选型清单 / 动态简报：复用 `assets/brand-card.html` 的同一套 CSS 与版式组件（纸感底色、衬线标题、序号分节、细线表格、判断高亮块），正文按 `references/output-templates.md` 对应模板填充。
- HTML 不得新增 md 中没有核验过的事实；事实与判断分离、价格口径、来源与日期、版权声明均与 md 一致。
- HTML 图片**只用 md 中记录的官网图片直链**，禁止引用仅本机的 `images/...` 相对路径（公开仓库与平台预览会断链）；无直链时显示「官网首页推荐图未获取」占位，不用无关图顶替。
- 命名与 md 同主名、同目录：`{品牌名}-{YYYY-MM-DD}.html`（其余三类同理）。

### 4. 设计师视角加工
每个品牌必须额外给出三段判断，且明确标为「判断」而非事实：
- **设计语言**：风格关键词、造型特征、常用材质与工艺、色彩倾向
- **适配与借鉴**：适合什么空间/客群，设计师可借鉴的手法
- **落地提醒**：交期、定制自由度、进口与代理、售后、预算或风格翻车风险

### 5. 归档并写入仓库（默认自动）
单品牌卡出卡后默认执行归档，不必等用户开口：按 `assets/brand-card-template.md` 把成品卡片存入 `brand-archive/`，文件名用 `{品牌名}-{YYYY-MM-DD}.md`，同时按 3c 生成同主名的 `.html` 视觉版，并填写「上次核验 / 建议复核日期（默认 +6 个月）」。写入后检查本 skill 目录下是否存在 `scripts/sync_to_github.py`：存在则立刻执行 `python scripts/sync_to_github.py --card "{文件名}"`，脚本会剔除仅本地内容、把本地图片引用换成文字占位，再一并写入公开仓库并回报 commit 链接；脚本不存在或推送失败时保留本地文件，如实说明原因，不阻塞出卡结果。

后续查询同品牌时先读已有卡片，按 `brand-archive/README.md` 的「必复核 5 项」判断是否超期并复核；来不及复核时须标注「卡片已超期，未复核」，避免把旧数据当成当前状态。

## 硬性规则

1. **事实与判断分离**：可核验事实标注来源与查询日期；主观评价归入「判断」段落，不加来源标注。
2. **不编造易变数据**：价格、门店数、成立年份、材质参数、新品信息一律以检索结果为准。查不到写「未核验」，禁止估算或凭印象填写；官网无标价时可按 T3 规则给「参考价（非成交价）」，见 `research-workflow.md`。
3. **价格必须带口径**：注明币种、单品/整套/系列、标价或活动价、渠道及性质（官方/授权/代购单列）、地区与查询日期，并标「参考价 ≠ 成交价」。海外品牌不得擅自做汇率换算；如需换算，注明汇率与日期。
4. **不确定就标出来**：信息冲突、来源单一、疑似过时，用「待核验」标注并说明分歧点。
5. **面向设计决策**：任何结论都要能回答「对做方案有什么用」，避免纯品牌史或营销话术搬运。
6. **设计师链接须核验**：设计师个人网站/工作室链接须实际访问确认有效后再附；没有独立个人站或无法核验时写「未核验」或「无独立个人站」，禁止凭姓名猜域名。品牌官网的设计师介绍页可作替代链接，并注明为品牌官方页。
7. **本地画册须标年份与出处**：本地画册作为 T1/T2 资料引用时，必须写明画册年份与文件名，不得把旧画册当成当前在售产品线；新品、价格、门店一律联网复核。
8. **归档卡有保质期**：复用超过「建议复核日期」的卡片前，须按 `brand-archive/README.md` 的 5 项清单复核并更新日期；未复核不得把旧数据当成现状，须标注「卡片已超期，未复核」。
9. **双格式内容一致**：Markdown 与 HTML 必须成对输出、内容一致；HTML 不得新增未核验事实，不得引用仅本地的图片路径（只用官网图片直链）。

## 资源

- `references/brand-profile-schema.md` — 14 维品牌档案字段标准与填写口径
- `references/research-workflow.md` — 检索顺序、全球信息源分级、核验与冲突处理
- `references/output-templates.md` — 单品牌卡 / 对比矩阵 / 选型清单 / 动态简报模板
- `references/brand-index.md` — 国内外家具品牌分类索引（仅作检索起点，具体参数须实时核验）
- `brand-archive/README.md` — 品牌归档库说明
- `assets/brand-card-template.md` — 可直接复制填写的空白品牌卡
- `assets/brand-card.html` — HTML 视觉版模板（纸感排版 + 内联 CSS，离线可开、可打印）
