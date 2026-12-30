# 考試範本包路線圖 Exam Roadmap

原則：慢慢加入更多考試、生成更多溫習資源。每週排程跟呢份 roadmap 逐個加／深化範本包；每包跟 [Academy Format](ACADEMY_FORMAT.md)，官方格式核實先填數字，查唔到標未核實唔估，題目自創嚴禁 exam dumps。

狀態定義：`已完成`（結構+內容可用）／`待深化`（結構齊全、內容精簡或官方格式待核實）／`製作中`／`未開始`。

## 今日批次（2026-12-19，v1.1.0）已完成

今日新增 8 個包（連原有 CCNA／AZ-802／AI／空白，總數 12 包）：

| 考試 | 包 id | 官方格式核實 | 狀態 |
|---|---|---|---|
| Microsoft AZ-900 | `az900-demo` | 考綱權重+合格 700 已核實；時長/題數官方未公布 | 待深化（補題量） |
| Microsoft AI-901（更新原 AI 包） | `azure-ai-demo` | AI-901/AI-103 已上線取代 AI-900/AI-102（官方頁核實，退休確實日期未核實）；權重+合格已核實 | 待深化 |
| AWS AI Practitioner AIF-C01 | `aws-aif-demo` | 90 分鐘/65 題/700/含繁中 全核實 | 已完成（精簡版） |
| Google Generative AI Leader | `google-genai-demo` | 90 分鐘/50–60 題/合格未公佈 全核實 | 已完成（精簡版） |
| Google Cloud Digital Leader | `google-cdl-demo` | 90 分鐘/50–60 題/合格未公佈 全核實 | 已完成（精簡版） |
| AWS Cloud Practitioner | `aws-clf-demo` | 官方數字未核實（擷取失敗），examFormat 留空 | 待深化（先核實官方格式） |
| CompTIA Security+ | `comptia-security-demo` | 未核實，examFormat 留空 | 待深化（先核實） |
| CompTIA Network+ | `comptia-network-demo` | 未核實，examFormat 留空 | 待深化（先核實） |
| ITIL 4 Foundation | `itil4-demo` | 未核實，examFormat 留空 | 待深化（先核實） |
| Cisco CCNA 200-301 v1.1（原有升級） | `ccna-demo` | 120 分鐘/六範疇權重已核實 | 待深化（補題量） |
| Microsoft AZ-802（原有升級，Academy 完整示範） | `az802-demo` | 七範疇權重+合格 700 已核實；時長/題數未公布 | 待深化（單字 8–10/模塊、題量） |
| 空白通用範本 | `blank-template` | — | 已完成 |

## 每週批次（2026-12-23，v1.2.0）已完成

| 考試 | 包 id | 官方格式核實 | 狀態 |
|---|---|---|---|
| Microsoft AZ-104 Azure Administrator | `az104-demo` | 考綱 2026-04-17 版五範疇權重+合格 700 已核實（官方 Study Guide，2026-12-23）；時長/題數/語言清單官方未列標未核實 | 待深化（補題量至每模塊 8–10 題） |

## 每週批次（2026-12-30，v1.3.0）已完成

| 考試 | 包 id | 官方格式核實 | 狀態 |
|---|---|---|---|
| Cisco CCNA Cybersecurity 200-201 CCNACBR v1.2（路線圖原稱 CyberOps Associate，官方現行名稱已更新） | `ccna-cybersecurity-demo` | 120 分鐘／英文／US$300 或 Learning Credits／五範疇權重 20/25/20/20/15% 已核實（Cisco 官方考試頁＋v1.2 考綱 PDF，2026-12-30）；題數／合格分官方未公布標未核實 | 待深化（補題量至每模塊 8–10 題） |

## 待加入優先次序（每週排程跟住做，按 Kenny 路線 Microsoft→Cisco→AI→雲端）

| 優先 | 考試 | 狀態 | 備註 |
|---|---|---|---|
| 1 | Cisco DevNet Associate | 未開始 | Cisco 自動化方向，同 CCNA 自動化範疇銜接（下週預告） |
| 2 | AWS Solutions Architect Associate | 未開始 | 雲端架構主線 |
| 3 | Google Associate Cloud Engineer | 未開始 | Google 雲端實作 |
| 4 | ISC2 CC (Certified in Cybersecurity) | 未開始 | 安全入門，官方格式先核實 |
| 5 | PMI CAPM | 未開始 | 項目管理入門，官方格式先核實（目錄已列未核實） |
| 6 | PMI PMP | 未開始 | CAPM 之後，官方格式先核實 |
| 7 | Microsoft AI-103 Azure AI Apps and Agents Developer | 未開始 | AI-901 之後嘅 AI 路線 |

## 深化計劃（現有包逐個補滿）
1. **官方格式核實補完**：AWS CLF、CompTIA Security+/Network+、ITIL 4、PMI CAPM/PMP 官方時長/題數/合格/權重（等官方頁擷取恢復或經瀏覽器核實），核實後填 examFormat + 目錄。
2. **題量擴充**：每包由精簡版（每模塊 2–3 題）擴到每模塊 8–10 題，題型比例跟官方；五層詳解覆蓋全部題目。
3. **模塊內容補滿**：理論考點卡加深、英文單字每模塊 8–10 個、影片章節對接真實課程章節、Lab 逐行指令補齊。
4. **AZ-802 完整示範深化**：10 模塊內容由精簡擴到完整溫習資源（對齊 AZ-802 平台深度）。
5. 每週排程節奏建議：一週一個新包或一個深化包，完成後更新本表狀態 + CHANGELOG + 合併報告。
