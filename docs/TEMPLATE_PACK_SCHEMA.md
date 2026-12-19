# 範本包格式 Template Pack Schema（v1.1）

證途鑄考 CertAnvil Studio 係**底層備考引擎**；範本包（Template Pack）係俾上層「持續進修平台」同任何第三方直接用嘅公開格式：一個 JSON 檔描述一張證書嘅考綱結構、模塊、練習題、翻卡同路線資訊，引擎匯入後即刻生成完整備考平台（配速、模塊學習、模擬考、翻卡、錯題本、掌握度）。

Machine-readable 版本：[`template-pack.schema.json`](../template-pack.schema.json)（JSON Schema draft-07）。

## 版本與向後相容原則

- `schemaVersion` 必填，格式 `主版本.次版本`，目前 `1.1`。引擎接受所有 `1.x`，1.0 舊包照樣匯入（新欄位全部選填）。
- 次版本只加選填欄位，唔改既有欄位語意；舊引擎遇到唔識嘅欄位必須忽略，唔可崩潰。
- 主版本變更（`2.0`）先可以改必填欄位；引擎遇到唔支援主版本要誠實報錯，唔可靜默匯入。
- 題目必須自創練習題並標示；**嚴禁 exam dumps、真題外洩、盜版題庫**。內容只可用公開考綱結構。

## 欄位定義

### 頂層

| 欄位 | 必填 | 類型 | 說明 |
|---|---|---|---|
| `schemaVersion` | ✅ | string | 如 `"1.0"` |
| `id` | ✅ | string | 唯一識別，kebab-case，如 `ccna-demo` |
| `name` | ✅ | string | 顯示名稱 |
| `certification` | ✅ | object | 證書資料（見下） |
| `prerequisites` | 選填 | string[] | 前置證書／技能，俾進修平台排次序 |
| `pathway` | 選填 | object | 路線階段（見下） |
| `estimatedHours` | 選填 | number | 預計總備考時數 |
| `tags` | 選填 | string[] | 分類，如 `network`、`microsoft`、`ai`、`azure` |
| `resources` | 選填 | object[] | 官方資源連結 `{title,url}`，只放官方／合法免費資源 |
| `modules` | ✅ | object[] | 至少一個模塊 |

### certification

| 欄位 | 必填 | 說明 |
|---|---|---|
| `name` | ✅ | 證書全名 |
| `vendor` | 選填 | 供應商，如 Cisco／Microsoft |
| `level` | 選填 | 級別，如 Fundamentals／Associate |
| `officialSyllabusUrl` | 選填 | 官方考綱連結 |
| `examLanguage` | 選填 | 考試語言 |
| `passingScore` | 選填 | 合格分數（唔肯定就寫「以官方公佈為準」，唔好填假數字） |
| `durationMinutes` | 選填 | 考試時長（分鐘） |

### pathway（多證書路線）

| 欄位 | 說明 |
|---|---|
| `stage` | 路線階段識別，如 `network-foundation`、`ai-foundation` |
| `order` | 建議次序（數字，細先） |
| `next` | 之後可接嘅證書／階段 id 陣列 |

持續進修平台可用 `prerequisites` + `pathway` + `estimatedHours` + `tags` 組合成自定學習計劃，唔使知引擎內部實作。

### modules[]

| 欄位 | 必填 | 說明 |
|---|---|---|
| `id` / `title` | ✅ | 模塊識別與名稱；英文術語用「繁體中文 (English Term)」格式 |
| `weight` | 選填 | 考綱權重百分比，影響掌握度加權 |
| `estimatedMinutes` | 選填 | 預計學習分鐘，影響配速計算 |
| `theory[]` | 選填 | 理論要點（string 陣列） |
| `videos[]` | 選填 | `{title,url}`，只放官方／合法連結 |
| `lab[]` | 選填 | Lab／練習步驟 |
| `caseStudy` | 選填 | 本地（香港）案例 |
| `terms[]` | 選填 | `{zh,en,note}` 英文術語拆解 |
| `questions[]` | 選填 | 自創練習題（見下） |
| `cards[]` | 選填 | 翻卡 `{front,back}`，間隔重溫 1→3→7→14→30 日 |

### questions[]

| 欄位 | 必填 | 說明 |
|---|---|---|
| `id` | ✅ | 唯一識別 |
| `q` | ✅ | 題幹，開頭標示「（自創練習題）」 |
| `options[]` | ✅ | 至少 2 個選項 |
| `answer` | ✅ | 正確選項索引（0 起），必須喺選項範圍內 |
| `explain` | 選填 | 解釋 |
| `errorType` | 選填 | 錯因分類：`concept`／`term`／`careless`／`time` |

## 驗證規則（引擎匯入時執行）

1. 必須係 JSON 物件；`schemaVersion` 主版本必須係 `1`。
2. `id`、`name`、`certification.name` 必填；`modules` 至少一個，每個有 `id`、`title`。
3. 每條題 `options` 至少 2 個，`answer` 喺範圍內。
4. 驗證失敗：列出全部錯誤、唔匯入、唔崩潰、保留現有範本包。

## 範例

見 [`samples/`](../samples/)：`ccna-demo.pack.json`、`az802-demo.pack.json`、`azure-ai-demo.pack.json`、`blank-template.pack.json`（空白通用範本，自己填）。

## v1.1 新增：官方考試格式 examFormat（選填）

配合官方考試設計；數字必須核實官方頁先填，查唔到填 `null` 並註明未核實，唔好估。

| 欄位 | 說明 |
|---|---|
| `durationMinutes` / `questionCount` | 官方時長／題數（number 或 null=未核實/未公布） |
| `questionTypes[]` | `single`／`multi`／`yesno`／`case`／`ordering` |
| `passingScore` | 合格分數文字，如 `700 / 1000`；官方未公佈就如實寫 |
| `languages[]` / `delivery` / `retakePolicy` | 語言、交付方式（考場/線上監考）、重考政策 |
| `blueprint[{domain,weight}]` | 官方考綱範疇權重；模塊用 `blueprintDomain` 對應，模擬考按此出範疇報告 |
| `officialLinks[{title,url}]` | 官方連結 |
| `lastVerified` / `status` | 核實日期（YYYY-MM-DD）／現行狀態（退休、改版） |

無 `examFormat` 嘅舊包：引擎用預設值（90 分鐘/50 題）計時，唔會崩。

## v1.1 新增：Academy Format 欄位（全部選填）

溫習資源標準格式見 [ACADEMY_FORMAT.md](ACADEMY_FORMAT.md)。

- 頂層 `toolbox{mindset[],quickTables[{title,rows[][]}],reflexTable[{situation,action}],resources[{title,url}]}` — 專區 A 考前工具箱。
- `modules[].tabs` 五分頁：`theory{keyPoints,officialExcerpts[{quote,url,note}],redLines[{item,limit}],diagram{title,nodes[{label,detail}]},vocab[{en,zh,example}]}`、`video{chapters[{title,url}],speedPlan[],mustCatch[],searchKeywords[],sandbox{title,url,note}}`、`lab{steps[],commands[{cmd,note}],checkpoints[{expect}],blindTyping{target,hint},spotError{prompt,options,answer,explain}}`、`hkCase{cases[{scenario,need}],translationTable[{need,keywords,answer}]}`、`quiz{questions[]}`（同 `modules[].questions` 合併，id 去重）。
- 頂層 `mockExams[{id,title,count,noReturn}]` — 專區 C 三套模擬考定義。
- 頂層 `flashcards[{front,back,moduleId}]` — 專區 D 翻卡（同模塊 cards 合併）。
- 題目擴充：`type`（single/multi/yesno/case/ordering，預設 single）、`scenario`（情境題組）、`hint`（題眼提示）、`blueprintDomain`、`explanationLayers{answer,why,whyNot,keyword,memory}` 五層剖析。`multi`／`ordering` 嘅 `answer` 係索引陣列（ordering 要係正確順序、唔可重複）；其餘係單一索引。
- 缺欄位：引擎誠實顯示「此範本包未提供」，唔填假內容。

## 驗證規則補充（v1.1）
5. `examFormat.durationMinutes/questionCount` 如填必須係正數或 null；`questionTypes` 只可含五種題型；`blueprint` 每項要有 domain 同數字 weight。
6. `multi`/`ordering` 答案陣列必須喺選項範圍內；ordering 唔可重複。
