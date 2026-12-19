# 溫習資源標準格式 Academy Format（v1.1）

證途鑄考 CertAnvil Studio 嘅「溫習資源標準格式」，抽象自 AZ-802／CCNA All-in-One 互動學習學院格式，唔綁任何一張證書：任何範本包按呢個格式填內容，引擎即刻呈現同一套學習體驗。格式欄位定義見 [TEMPLATE_PACK_SCHEMA.md](TEMPLATE_PACK_SCHEMA.md)；全部欄位選填、向後相容舊包，缺欄位引擎誠實顯示「此範本包未提供」，唔填假內容。

## 頂部配速列（Pacing Bar）

- 考試日期選擇器（同今日頁同步）、倒數日數、完成百分比（已完成模塊／總模塊）。
- 每日配速：剩餘學習分鐘 ÷（剩餘日數 − 2 日重溫）倒推；太趕誠實建議延後／加時／攻高權重。
- 進度燈：🟢 節奏合理、🟡 未設定日期、🔴 時間偏緊或已過期。
- 距離考試 < 7 日進入紅色衝刺提示；今日建議模塊 = 掌握度最低模塊高亮。
- 固定提示：先重溫 30 分鐘 + 5 題快測，再攻新模塊。
- 移動端收緊：配速列自動換行、隱藏次要提示，頂部唔霸屏（優先過桌面規格）。

## 四大專區

### 專區 A：考前工具箱（`toolbox`）
- `mindset[]` 心法：答題策略、題眼習慣。
- `quickTables[]` 速算表／規格紅線表：`{title, rows[][]}`。
- `reflexTable[]` 排錯反射表：`{situation, action}`，見症狀即知第一步。
- `resources[]` 官方資源總庫連結：只放官方／合法免費資源。

### 專區 B：模塊學習（`modules[]`，每模塊 5 分頁 `tabs`）
- **Tab 1 理論圖解** `tabs.theory`：`keyPoints[]` 考點卡；`officialExcerpts[]` 官方原文精選（只可短引 + 連結，唔大段抄襲）；`redLines[]` 規格紅線表；`diagram{nodes[{label,detail}]}` 互動圖節點（撳節點顯示詳情，SVG／按鈕皆可）；`vocab[]` 英文單字認樣（完整包建議每模塊 8–10 個，繁中 (English) 格式）。
- **Tab 2 影片導航** `tabs.video`：`chapters[]` 課程章節對接連結；`speedPlan[]` 倍速分段建議；`mustCatch[]` 必抓重點（建議 3 個）；`searchKeywords[]` 名師搜尋關鍵字；`sandbox{title,url,note}` 沙盒實驗；已看勾選（進度存裝置）。
- **Tab 3 零跳步 Lab** `tabs.lab`：`steps[]` GUI 路徑逐行步驟；`commands[{cmd,note}]` 逐行指令一鍵複製 + 考點備註；`checkpoints[{expect}]` 預期輸出；`blindTyping{target,hint}` 盲打比對器；`spotError{prompt,options,answer,explain}` 找茬小遊戲。
- **Tab 4 香港案例** `tabs.hkCase`：`cases[]` 本地場景；`translationTable[]` 轉譯表「管理需求 → 英文題幹關鍵字 → 正確功能／指令」，訓練將中文需求譯成英文題眼。
- **Tab 5 題庫** `tabs.quiz.questions[]`（同 `modules[].questions[]` 合併）：題型單選 `single`／多選 `multi`／Yes-No `yesno`／情境題組 `case`（`scenario` 欄位）／排序 `ordering`；`hint` 題眼提示；閉卷作答；`explanationLayers{answer,why,whyNot,keyword,memory}` 五層剖析詳解；答錯一鍵入錯題本。題目必須自創並標示，嚴禁 exam dumps。

### 專區 C：模擬考場（`mockExams[]` + `examFormat`）
- 3 套模擬考定義：`{id,title,count,noReturn}`，其中一套建議不可返回區段練習。
- 按官方 `examFormat` 計時：官方比例縮放（時長 × 題數／官方題數）／官方全時長／自訂分鐘三種模式；無 `examFormat` 用預設值唔崩。
- 標記 flag、交卷前回顧清單（已答／未答／已標記）、不可返回模式鎖上一題。
- 卡題 60 秒提醒：標記跳過，回顧再諗。
- 交卷後按官方 blueprint 範疇權重出範疇分數報告 + 錯因分類 + 弱點傳送門（跳去最弱模塊）。

### 專區 D：翻卡＋錯題本（`flashcards[]` + `modules[].cards[]`）
- 按模塊篩選、撳卡翻轉、記得／未記得，間隔重溫 1→3→7→14→30 日。
- Anki 分號 CSV 匯出（`front;back;tags`）。
- 錯題三段式重練：第一段睇詳解 → 第二段遮答案重做（顯示正確答案核對）→ 第三段確認掌握移走。

## 版面規格
- 桌面（≥1024px）：左導航樹 + 右主區；配速列喺主區上方。
- iPad／手機：抽屜目錄（☰ 按鈕開合），首屏見學習內容，版面寬鬆唔逼。
- 一般模式：今日／A 工具箱／B 模塊／C 模擬考／D 翻卡／官方考試目錄；進階模式加錯題本／AI／範本包／設定。
- 三語繁／簡／英即時切換；全站無廣告。

## 官方考試配合（examFormat）
範本包可帶 `examFormat` 描述官方設計：`durationMinutes`、`questionCount`、`questionTypes`、`passingScore`、`languages`、`delivery`、`retakePolicy`、`blueprint[{domain,weight}]`、`officialLinks`、`lastVerified`、`status`。數字必須核實官方頁先填，查唔到填 `null` + 註明未核實，唔好估。引擎「官方考試目錄」比較各考試格式並附免責聲明（非官方附屬，以官方為準）。

## 範本包作者提示詞範本（俾用家／AI 生成新證書溫習資源包）

複製以下提示詞，填入證書資料，俾 AI 或自己跟住做：

```text
你係溫習資源包作者。按 CertAnvil Academy Format（schemaVersion 1.1）為生成一個 JSON 範本包。

鐵則：
1. 只用公開官方考綱結構；題目全部自創並喺題幹開頭標示「（自創練習題）」，嚴禁 exam dumps／真題／盜版題庫。
2. 官方考試格式（時長/題數/題型/合格分/語言/交付/範疇權重）必須查官方頁核實，附 officialLinks 同 lastVerified 日期；查唔到填 null 並註明未核實，唔好估數字。
3. 官方原文只可短引加連結，唔好大段抄襲。
4. 結構齊全：certification、prerequisites、pathway、estimatedHours、tags、examFormat、
toolbox（心法/速算紅線表/排錯反射表/官方資源）、
modules（對應官方範疇、weight 跟官方權重、每模塊 tabs 五分頁：
theory 考點卡+官方短引+紅線表+互動圖節點+8-10 英文單字、
video 章節對接+倍速分段+必抓3重點+搜尋關鍵字+沙盒、
lab GUI路徑+逐行指令+Checkpoint+盲打+找茬、
hkCase 香港案例+轉譯表、
quiz 自創題連 hint 題眼+五層剖析詳解）、
mockExams 3 套、flashcards。
5. 題型混合：single/multi/yesno/case/ordering；multi 同 ordering 嘅 answer 係陣列。
6. 每模塊至少 2-3 題連詳解；全包翻卡至少 6 張；內容精簡但唔好空殼，缺資料誠實留空。
7. 輸出前自我驗證：JSON 合法、schemaVersion "1.1"、每題 answer 喺選項範圍內、權重總和約 100。
```

## 示範包完整度（誠實標示）
- **AZ-802 包最完整**：10 模塊、每模塊五分頁結構齊全、五層詳解示範題、工具箱、三套模擬考；內容精簡（每模塊理論 3 點、單字 3 個，未達完整包 8–10 單字標準），屬結構示範 + 精簡內容，深化計劃見 EXAM_ROADMAP.md。
- 其他包：工具箱 + 模塊五分頁結構示範，內容精簡；官方格式未核實嘅包（AWS CLF／CompTIA／ITIL）examFormat 數字留空待核實。
