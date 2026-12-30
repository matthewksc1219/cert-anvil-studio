# 實操模擬專區（E 專區）資源核實清單

核實日期：2026-12-30。逐個查官方頁先入平台；查唔到嘅條款標「未核實」，唔估。要綁卡嘅明示，唔推介開戶、唔自動申請。

## AZ-802

| 資源 | URL | 免費／帳戶／綁卡 | 備註 |
|---|---|---|---|
| Microsoft Learn Windows Server 學習瀏覽 | https://learn.microsoft.com/en-us/training/paths/deploy-manage-active-directory-domain-services | 免費；閱讀帳戶要求未核實；官方頁未提及綁卡 | 按模塊揀學習單元 |
| AZ-802 官方 Study Guide | https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-802 | 免費公開閱讀 | 對照考綱範疇 |
| 官方免費 Practice Assessment 清單 | https://learn.microsoft.com/en-us/credentials/certifications/practice-assessments-for-microsoft-certifications | 免費（官方明示）；要登入 | 清單有 AZ-802 條目，但認證頁寫未推出，講法矛盾，以登入後實際為準 |
| Evaluation Center Windows Server 2025 | https://www.microsoft.com/en-us/evalcenter/download-windows-server-2025 | 免費評估 180 日；可能要登記表；未提及綁卡 | ISO／VHD 裝入本機 VM，唔好用喺生產 |
| 安裝 Hyper-V 文件 | https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/create-a-virtual-machine-in-hyper-v | 免費文件 | Home 版唔支援 Hyper-V |
| Azure 免費帳戶條款（成本守門） | https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account-c | 要信用卡驗證（香港只收信用卡），可能約 US$1 暫時授權 | 只作風險提示，唔推介為練習開戶 |

## CCNA

| 資源 | URL | 免費／帳戶／綁卡 | 備註 |
|---|---|---|---|
| Cisco Packet Tracer | https://www.netacad.com/cisco-packet-tracer | 免費（合資格 NetAcad 學員）；要免費帳戶＋報讀入門內容；綁卡未提及 | CCNA 日常實操主力 |
| NetAcad Lab 下載頁 | https://www.netacad.com/resources/lab-downloads?courseLang=en-US | 登入後免費下載 | Windows／macOS／Ubuntu |
| Cisco DevNet Sandbox | https://developer.cisco.com/sandbox | 免費（官方明示）；要 Cisco.com 帳戶；綁卡未提及 | 真實環境試 API；session 結束清除 |
| CML-Free 官方介紹 | https://blogs.cisco.com/learning/cisco-modeling-labs-free-get-free-hands-on-practice-in-network-simulation | 免費版（2.11 起 5＋5 節點）；要登記；綁卡未提及 | 非商業用途，硬件門檻較高 |
| Learning Network CCNA Practice | https://learningnetwork.cisco.com/s/article/200-301-ccna-practice | 免費練習題；登入要求未核實 | 官方明示唔代表真題 |

## CompTIA Security+

| 資源 | URL | 免費／帳戶／綁卡 | 備註 |
|---|---|---|---|
| TryHackMe 免費房間 | https://tryhackme.com/free-rooms | 650+ 免費房間；要免費帳戶；官方明示唔使信用卡 | Premium 另購 |
| TryHackMe Pre Security | https://tryhackme.com/path/outline/beginner | 入門房間免費，完整路徑 Premium；逐間免費未核實 | 保安概念打底 |
| TryHackMe SOC Level 1 | https://tryhackme.com/path/outline/blueteam | 入門房間免費，完整路徑 Premium；逐間免費未核實 | SIEM／日誌分析 |
| LetsDefend Basic | https://app.letsdefend.io/pricing | Basic 免費，VIP US$24.99/月起；要帳戶；綁卡未核實 | 官方公告課程正搬去 Hack The Box |
| Blue Team Labs Online | https://blueteamlabs.online | 免費層官方講法不一致；Pro £15/月；要註冊；綁卡未核實 | 程度偏進階，以註冊後實際為準 |
| CompTIA 官方練習題 | https://www.comptia.org/en-eu/certifications/security/v7/practice-questions/ | 免費公開閱讀 10 條連答案 | 唔好當真題 |

## 自家模擬器（原創，唔抄介面）

- 指令模擬器：PowerShell（AZ-802）12 任務、Cisco IOS（CCNA）12 任務，打啱過關、錯有提示、可睇答案重做。
- 排錯模擬：7 情境（AZ-802 登入／儲存、CCNA 連通性、Security+ 日誌／釣魚／防火牆），逐步揀診斷路徑即時回饋。
- 子網計算練習（CCNA）：隨機出題、逐步提示、計分，答啱 5 題計完成。
- 雲端主控台模擬任務（AZ-802）：4 任務仿 Azure 設定流程，標明模擬唔係真 Azure，唔使帳戶。
- 完成進度計入模塊掌握度：題庫 60%＋模塊完成 25%＋實操 15%（冇實操嘅模塊維持題庫 70%＋完成 30%）。做完可跳 3 題快測。
- 其餘範本包架構預留，誠實標「整理中」，跟每週擴充逐步補。
