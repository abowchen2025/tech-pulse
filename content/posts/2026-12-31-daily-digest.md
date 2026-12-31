---
title: "中國機器狗出口管制上路，Anthropic 為裝置檢查道歉"
date: 2026-12-31T09:00:00+08:00
description: "中國管制機器狗出口，Anthropic道歉，AI執行長將赴國會。"
tags: ["physical-ai", "ai-policy", "export-control", "anthropic"]
glossary_term: "裝置指紋"
draft: false
---

## 30秒看重點

- 中國對部分足式機器人的出口許可要求，已在本週二（2026.12.29）生效。
- Anthropic 在 Claude 桌面版暗中測試裝置檢查，引發批評後停用並道歉。
- 五家 AI 公司執行長同意在 2027.02.09 出席美國眾議院聽證會。

## 中國管制機器狗出口，哪些產品受影響？

中國業者要把部分足式機器人賣到海外，
從本週二（2026.12.29）起得先取得許可
。管制清單
鎖定速度快、重量大或耐惡劣環境的機型，也涵蓋相關軟體、技術與高扭力關節
。多數人形機器人硬體則
不在管制範圍
。

> **名詞小教室**：高扭力關節是機器人腿部能輸出很大轉動力道的馬達組件。轉開很緊的瓶蓋需要手腕出力，機器狗背著重物爬樓梯時，靠的就是關節的這種力氣。

這項措施是許可制，並非全面禁止出口。
分析人士認為，西方開發商會最早感受到影響
。本次查到的資料沒有列出速度與重量的具體門檻，也還看不到許可審核需要多久。

## Claude 桌面版偷偷檢查了什麼？

Anthropic 在
2026.12.15 至 12.27
 對部分使用者執行一項未事先告知的防詐欺測試，對象是
免費版與 Pro、Max、Ultra 方案中，不到一成的桌面版帳號
。一名研究者
公開程式內的加密模組細節
後，外界才注意到這件事。公司解釋，目的是
找出大量註冊的帳號農場，以及轉售使用權的人
。

> **名詞小教室**：裝置指紋是把電腦的多項特徵組合起來，用來辨認是不是同一台機器。就像靠車型、顏色和刮痕認車，不看車牌也可能認得出來。

Anthropic 表示沒有
蒐集對話、文件或使用者輸入的內容
，但承認程式的存取能力
超出測試所需
。測試目前已關閉，蒐集到的資料
除法律要求保留的部分外，將予以刪除
。工程師 Addy Osmani 也在本週二（2026.12.29）公開道歉。

手機版同樣含有相關程式。iOS 與 Android 上的功能
已停止蒐集，但移除程式碼的更新還沒推出
。

> **利益揭露**：本快報由 Anthropic 開發的 Claude 模型產生，本則新聞涉及開發商本身，建議讀者一併查看文末原始報導。

## 五大 AI 執行長為何要到美國國會作證？

美國眾議院能源和商務委員會在本週二（2026.12.29）敲定聽證會名單與日期。出席者是 
Anthropic 的 Dario Amodei、Google 母公司 Alphabet 的 Sundar Pichai、Meta 的 Mark Zuckerberg、OpenAI 的 Sam Altman 與 SpaceX 的 Elon Musk
。五人
都是自願出席
，委員會沒有動用傳票。

相較於 2026.12.16 僅宣布要開聽證會、
未列日期與證人
，這次的進展是兩者都已確定。議員預計追問
AI 安全、業者日益擴大的市場主導力，以及是否支持新監管規則
。

這場聽證會的分量在於時機。
即將掌握參眾兩院多數的民主黨，對聯邦層級的 AI 監管態度比前任多數黨積極
。不過聽證會本身不會產生法律效力，後續仍要看法案內容與立法進度。

## 編輯觀點

我認為 Anthropic 這次在 Claude 桌面版做的裝置檢查，最大的問題是沒有事先講。抓帳號農場是合理的需求。有人大量開帳號再轉賣使用權，代價可能落到守規矩的付費用戶身上，公司出手處理，我可以理解。

可是桌面程式裝在使用者自己的電腦裡，能碰到的東西通常比網頁多。公司說沒有蒐集對話和文件，同時承認程式能碰的範圍超過需要。前者目前主要是廠商的說法，後者代表界線有一部分得靠公司自律。使用者事先不知道有這段程式，也就沒有機會拒絕，或乾脆不裝。

另一面也要交代：防濫用的方法如果全部公開，很容易被繞過。但告訴使用者「我們會檢查裝置特徵來防詐欺」，和公布判斷規則是兩回事。前者做得到，我看不出省略的理由。這類檢查以後會不會換個透明的方式回來，目前還不知道。接下來的隱私說明怎麼寫，比道歉更重要。

## 台灣視角

從中國採購機器狗或關節模組的台灣系統整合商，例如做廠區、電廠巡檢方案的業者，應向供應商確認型號是否列管、交期是否改變。維修備品和軟體更新是否需要另外申請許可，也適合寫進採購條件。台灣的馬達、減速機與控制器廠商可能接到替代來源的詢問，但能否接單要看規格和驗證結果。

企業導入 AI 桌面工具時，資安審查可以要求供應商列明用戶端蒐集哪些裝置資訊、何時啟用、如何通知。若這些資訊能間接識別個人，還需檢視是否符合《個人資料保護法》的告知要求。這次的桌面版測試
未涵蓋 Team、Enterprise 與 API 帳號
，但審查原則同樣適用。

## 明天值得關注

下週的 CES 2027（2027.01.06 至 01.09）可觀察機器人展示，
三星與 LG 已在準備人形機器人
。重點是廠商能否交代價格、出貨時間和實際工作場景。

另外兩件事也可追蹤：中國出口許可的第一批審核情況，以及 Claude 手機版何時推出移除相關程式的更新。

## 今日 GitHub Trend

**[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)** — 約 13 萬顆星。第三方追蹤報告在 2026.12.30 記錄的單日增幅約 
1,468
 至 
1,676
 顆，差異來自各自的統計方式或時間點。

這個專案讓 AI Agent 用一套命令列工具
讀取與搜尋 Twitter、Reddit、YouTube、GitHub、Bilibili 和小紅書
，並主打免付 API 費用。採用前建議先確認各平台的使用條款，以及工具會接觸哪些帳號資料。

## 常見問題 FAQ

### 中國的新規定等於禁止機器人出口嗎？

不等於。受管制的品項需要先申請許可，而且多數人形機器人硬體不在範圍內。實際會不會延誤出貨，目前還沒有足夠資料可以判斷。

### 我有用 Claude，現在要做什麼？

桌面版使用者請
確認程式已更新到最新版
。電腦裡若出現名為 Umber Finch 的檔案，
不能直接當成曾被掃描的證據
，因為程式在向伺服器詢問是否執行時就會建立它。

## 來源連結

- [Unitree Robotics — company profile, robots and news（Humanoids Daily）](https://www.humanoidsdaily.com/companies/unitree-robotics)
- [RobotToday Weekly November 30 – December 4, 2026](https://robottoday.com/article/robottoday-weekly-november-30-december-4-2026)
- [Anthropic's Osmani apologises for hidden check on Claude users' devices（The Next Web）](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)
- [Anthropic staffer apologizes for Claude test that critics likened to spyware（Yahoo Tech）](https://tech.yahoo.com/ai/claude/articles/anthropic-staffer-apologizes-claude-test-163054721.html)
- [Anthropic removes hidden device check from Claude Desktop, apologises（The Pioneer）](https://dailypioneer.com/technology/anthropic-removes-hidden-device-check-from-claude-desktop-apologises)
- [Anthropic Admits it Collected Device Data Through Claude Desktop（Privacy Guides）](https://www.privacyguides.org/news/2026/12/30/anthropic-admits-it-collected-device-data-through-claude-desktop/)
- [Anthropic Pulls Hidden Claude Device Scanner and Apologizes（Latin Times）](https://www.latintimes.com/anthropic-apologizes-hidden-claude-device-check-603687)
- [House Dems summon AI CEOs for hearing（Politico／Yahoo）](https://www.yahoo.com/news/politics/articles/house-dems-summon-ai-ceos-170011164.html)
- [House Committee Sets Feb. 9 AI Hearing With Five CEOs（InsiderFinance）](https://www.insiderfinance.io/news/house-committee-sets-feb-9-ai-hearing-with-five-ceos)
- [Five Tech CEOs Reportedly Agree to House AI Safety Hearing（TMCnet）](https://insight.tmcnet.com/insight/five-tech-ceos-reportedly-agree-to-house-ai-safety-hearing-80d319)
- [Musk, Altman and Zuckerberg to Testify on AI（iTechGuides）](https://www.itechguides.com/musk-altman-zuckerberg-ai-hearing/)
- [Tech CEOs to Face Heightened Congressional Scrutiny of AI（PYMNTS）](https://www.pymnts.com/legal/2026/tech-ceos-to-face-heightened-congressional-scrutiny-of-ai/)
- [Agent & Data 漲星日報 2026-12-30（GitHub）](https://github.com/Suzanneisgenius/sqldata/issues/57)
- [AI Open Source Trends Report 2026-12-30（GitHub）](https://github.com/HuggerHustle/ai-radar/issues/609)

---

> 這份快報由 AI 根據上方引用來源整理，每日 08:00 自動發佈。