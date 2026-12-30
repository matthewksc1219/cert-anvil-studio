# 證途鑄考 CertAnvil Studio

**底層備考引擎＋範本包格式**：匯入一個 JSON 範本包，即刻生成一張證書嘅完整備考平台——考試日期配速、每日任務、模塊學習（理論/影片/Lab/香港案例/題庫）、計時模擬考＋錯因分類、翻卡間隔重溫（Anki 匯出）、錯題本、掌握度/準備度、信心備考、英文術語拆解、AI 本機分析＋自帶最多 5 個 Agent（本地/免費優先）。

上層入口「持續進修平台」負責選證書路線、自定學習計劃、跨證書進度；本引擎係可重用核心，經公開介面整合（見 `docs/INTEGRATION.md`）。

- 內置 14 個示範包：CCNA、AZ-802（Academy Format 完整示範，10 模塊）、Microsoft AI-901、AZ-900、AZ-104、Cisco CCNA Cybersecurity（200-201 CCNACBR）、AWS AI Practitioner、AWS Cloud Practitioner、Google Generative AI Leader、Google Cloud Digital Leader、CompTIA Security+、CompTIA Network+、ITIL 4 Foundation、空白通用範本。全部自創練習題，**嚴禁 exam dumps**。
- 配合官方考試設計（v1.1）：`examFormat` 官方時長/題數/題型/合格/語言/交付/blueprint 權重（核實官方頁，未核實如實標示唔估數字）、官方考試目錄比較、模擬考按官方比例計時＋標記/回顧/不可返回區段＋範疇分數報告、題型單選/多選/Yes-No/情境題組/排序。
- 溫習資源標準格式 Academy Format：頂部配速列、五大專區 A 工具箱/B 模塊五分頁/C 模擬考場/D 翻卡錯題本/E 實操模擬專區（官方免費資源目錄＋自家指令／排錯／子網／雲端主控台模擬器，見 `docs/LAB_RESOURCES.md`），規格見 `docs/ACADEMY_FORMAT.md`；考試加入路線見 `docs/EXAM_ROADMAP.md`。
- 一般／進階雙模式；繁體中文／简体中文／English 即時切換。
- 全站無廣告（連示範位都冇）；無後端、無遙測；進度與 Key 只存你部裝置，匯出剔除 Key。
- 純前端 PWA：首次開啟需要網絡，之後離線可用。只上 GitHub＋GitHub Pages。
- 範本包格式：`docs/TEMPLATE_PACK_SCHEMA.md`＋`template-pack.schema.json`，範例喺 `samples/`。

## 快速開始
開 `index.html`（或 Pages 網址）→ 今日頁揀範本包、設定考試日期 → 一鍵開始今日任務。進階模式可匯入/編輯範本包、設定 AI Agent。

## 開發
```bash
python3 scripts/automate.py   # 測試 → 三語檢查 → 密鑰掃描 → 打包 zip + SHA-256 + manifest
python3 tests/test_platform.py
```

## 简体中文
底层备考引擎＋范本包格式：导入 JSON 范本包即生成证书备考平台（配速、模块、模拟考、翻卡、错题本、掌握度）。全站无广告，进度与 Key 只存设备。内置 CCNA／AZ-802／AI 证书示范包与空白范本，题目全部自创，严禁 exam dumps。

## English
An underlying exam-prep engine plus a template-pack format: import a JSON pack to spin up a full certification prep platform (pacing, modules, timed mocks with error breakdown, spaced-repetition flashcards, mistake book, mastery). No ads anywhere; progress and keys stay on your device. Built-in demo packs: CCNA, Microsoft AZ-802, an AI-certification pack, and a blank template. All questions are original — exam dumps are strictly prohibited.

MIT License. Readiness is a reference only and never guarantees a pass.
