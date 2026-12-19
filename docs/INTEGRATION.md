# 整合介面 Integration（俾持續進修平台／第三方）

分工：**持續進修平台**係用家入口（證書目錄、選路線、自定計劃、跨證書進度）；**證途鑄考 CertAnvil Studio** 係底層備考引擎（範本包格式、配速、模塊、模擬考、翻卡、錯題本、掌握度）。雙方只經下面公開介面溝通，唔假設對方內部實作。

## 1. 載入範本包（三種，揀一種）

### A. URL 參數（最簡單）
```
https://<pages-url>/index.html?pack=ccna-demo
```
`pack` 值係內置或已匯入自訂包嘅 `id`（`ccna-demo`／`az802-demo`／`azure-ai-demo`（AI-901）／`az900-demo`／`aws-aif-demo`／`aws-clf-demo`／`google-genai-demo`／`google-cdl-demo`／`comptia-security-demo`／`comptia-network-demo`／`itil4-demo`／`blank-template`）。

### B. postMessage（嵌入 iframe 時）
```js
iframe.contentWindow.postMessage({type:"certanvil:load-pack", pack:{/* 範本包 JSON，見 TEMPLATE_PACK_SCHEMA.md */}}, "*");
// 引擎回覆：{type:"certanvil:load-pack-result", ok:true/false, errors:[...]}
```
驗證失敗唔會匯入，`errors` 列明原因。

### C. localStorage 交接（同源跳轉時）
```js
localStorage.setItem("certanvil:handoff-pack", JSON.stringify(pack));
// 之後跳去引擎頁面；引擎載入時消費一次並刪除該 key
```

### D. 用家手動匯入
進階模式「範本包」頁：上載 JSON 檔或貼上 JSON，驗證通過即切換。

## 2. 讀取進度（跨證書）

```js
iframe.contentWindow.postMessage({type:"certanvil:get-progress"}, "*");
// 引擎回覆 {type:"certanvil:progress", data:{...}}
```
或用家喺「設定」匯出 `certanvil-progress.json`。格式（schemaVersion 1.0）：

```json
{
  "schemaVersion": "1.1",
  "exportedAt": "ISO 時間",
  "packId": "目前範本包 id",
  "examDate": "YYYY-MM-DD 或空",
  "dailyMinutes": 60,
  "progress": {
    "<packId>": {
      "done": {"<moduleId>": true},
      "confidence": {"<moduleId>": 1},
      "answers": {"<questionId>": 0},
      "wrong": {"<questionId>": {"picked": 1, "at": "YYYY-MM-DD"}},
      "cards": {"<cardId>": {"step": 0, "due": "YYYY-MM-DD"}},
      "mockHistory": [{"at": "ISO", "right": 8, "total": 10}],
      "tasksDone": {"YYYY-MM-DD-cards": true}
    }
  },
  "customPacks": ["自訂範本包陣列"]
}
```
**AI Key 永遠唔會出現喺進度匯出**（Key 只存裝置 session/localStorage，匯出剔除）。進修平台可用 `progress` 各 packId 計算跨證書完成度；掌握度公式：模塊 = 題庫答啱率×70% + 完成標記×30%，全包按 `weight` 加權。

## 3. 安全與誠實界線
- 範本包只用公開考綱結構、自創練習題；嚴禁 exam dumps。
- 引擎全站無廣告、無後端、無遙測；進度同 Key 唔上傳。
- 準備度只係參考，唔保證合格；合格分數等資料以官方公佈為準。

## 4. v1.1 官方考試配合
範本包 `examFormat`（官方時長/題數/題型/合格/語言/交付/blueprint 權重/officialLinks/lastVerified）同 Academy Format 欄位（toolbox/tabs/mockExams/flashcards）見 TEMPLATE_PACK_SCHEMA.md 同 ACADEMY_FORMAT.md；進修平台可用 examFormat 組官方考試目錄同比較。考試加入路線見 EXAM_ROADMAP.md。
