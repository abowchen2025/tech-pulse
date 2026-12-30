---
title: "Gemini 4 程式碼遭竊，新加坡起訴 Megaspeed：AI 資產防線受考驗"
date: 2026-12-30T09:00:00+08:00
description: "Google 證實 Gemini 4 程式碼被偷；星國起訴 Megaspeed。"
tags: ["generative-ai", "ai-policy", "google", "ai-chip"]
glossary_term: "模型權重"
draft: false
---

## 30秒看重點
- Google 表示，
駭客在 12 月 24 至 25 日入侵一個獨立的雲端測試環境
，複製走兩款 Gemini 4 模型的程式碼。
- 外界還不知道被拿走的內容有多少，也不知道是哪一部分程式碼。
- 雲端公司 Megaspeed 在新加坡被起訴，案件牽涉 
576 台搭載 Nvidia 晶片的伺服器
。
- 美國限制 AI 晶片輸往中國的法案，預計本週六（2027.01.02）生效。

## Gemini 4 的程式碼被偷，事情有多嚴重？

Google 在美國時間本週二（2026.12.29）揭露，有身分不明的攻擊者取得 
Gemini 4 Hydrogen 與 Gemini 4 Carbon
 的部分程式碼。入侵發生在上週四、週五（2026.12.24 至 12.25），
突破口是一個與員工憑證有關的漏洞
。受訪專家認為，
大型矽谷公司公開承認 AI 技術失竊，這是首例
。

Google 表示已切斷攻擊者的存取，目前
查無模型遭竄改或內部人員涉案的跡象，客戶、使用者與訓練資料也未見被越權存取
。公司
沒有公開漏洞細節與失竊程式碼的數量
，並正與執法單位合作調查。

嚴重程度要看拿走的是什麼。資安公司 SentinelOne 的研究員 Juan Andres Guerrero-Saade 認為，若只是讓模型回答問題的周邊軟體（推論系統），
不算太令人擔心
；若指的是模型權重，
風險就完全是另一個等級
。

> **名詞小教室**：模型權重 是 AI 模型訓練完後留下的大量數值，決定模型怎麼回答問題。可以想成廚師反覆試做後定下的配方比例，拿到配方的人，不必重新試做就能煮出相近的菜。

## 新加坡為什麼起訴 Megaspeed？

新加坡檢方在本週一（2026.12.28）
對雲端公司 Megaspeed 提出兩項罪名
。警方指控它與另一家公司 Aperia International 共謀，把伺服器非法轉給 Superphi，
總值約 1.62 億美元
。這些指控尚未經法院認定。

兩項罪名各對應一批貨。第一批是 
512 台 Dell 伺服器
，第二批是 
64 台華碩伺服器
。起訴依據是新加坡處理犯罪所得的法律，
並未援引美國的出口管制規定
。

本案受關注，是因為 Megaspeed 身處 Nvidia 晶片走私爭議的中心，而新加坡是
第一個對它提起刑事程序的司法管轄區
。
Nvidia 在新加坡案中沒有被起訴
。

> **名詞小教室**：Neocloud 是專門出租 AI 運算晶片的新型雲端業者，Megaspeed 即屬此類。就像不賣車、只出租高性能貨車的車行，客戶付租金就能使用昂貴設備。

## 編輯觀點

看完 Google 的公告，多數人大概會問：Gemini 4 是不是整個被搬走了？依目前公開的內容，還無法判斷。「模型程式碼」可以只是讓模型跑起來的軟體，也容易讓人聯想到權重，兩者輕重差很多。前者外流，像別人拿到餐廳的出菜流程；後者外流，等於連花大錢試出來的配方都被抄走。

我認為 Google 接下來最該講清楚的，就是權重有沒有包含在內。企業客戶要評估風險，投資人要判斷損失，都得先知道這一點。站在 Google 的角度，調查還在進行，講太細可能幫到攻擊者。公司在事發幾天內就公開，也向美國證管會申報，這些應該算進去。

我比較在意的另一件事是入口。出事的是測試環境，牽涉的是員工憑證。測試用的地方常被當成次要區域，但只要裡面放著真的東西，就得用正式環境的標準看守。至於這次的防護究竟缺了哪一塊，現有資訊還不足以下結論。權重是否外流，Google 還欠一句明白話。

## 台灣視角

伺服器品牌廠、代工廠與經銷商需要留意 Megaspeed 案中的出貨鏈。華碩生產的機器出現在第二項罪名中，但本次查到的報導沒有指控華碩不法。檢方同時指控 Aperia 
在向供應商採購時，對最終使用者做了不實陳述
，代表只憑買方聲明做查核，可能擋不住有心人。

美國新法也會
要求業者追蹤晶片去向以防走私
。台灣的 AI 伺服器廠商後續可能要配合更多位置查驗與客戶審查，實際負擔要看美國商務部的施行細則。

Gemini 事件則提醒台灣企業清查測試環境的帳號權限。數位發展部在 2026 年 11 月曾表示，已有
十餘家企業與網路平台通報遭 AI 代理工具攻擊受害
。

## 明天值得關注

美國晶片出口管制法案
預計本週六（2027.01.02）上路
。相較先前國會通過的消息，新進展是川普在 12 月 27 日表態不簽署，
讓法案自動生效
，北京則
揚言採取反制
。接下來要看反制內容，以及美國商務部如何訂定細則，其中
中國企業透過網路租用高階晶片的許可規定，期限是 60 天
。

## 常見問題 FAQ

### Gemini 使用者的個人資料有外洩嗎？
Google 的說法是目前沒有看到使用者資料遭越權存取的跡象，這一點尚待調查結果確認。本次查到的報導，也沒有提到 Google 要求使用者改密碼或採取其他動作。

### Megaspeed 被起訴，代表晶片走私到中國已經被證實了嗎？
還沒有。新加坡的兩項罪名處理的是伺服器轉移與犯罪所得，而且尚未定罪。美國檢方另外在本月指控中國商人 Shuwei Shao 等三人
共謀把 Nvidia 伺服器轉往中國
，這同樣有待法院審理。

## 來源連結
- [ABC News：Google says hacker stole code of two Gemini AI models](https://www.abc.net.au/news/2026-12-30/google-gemini-hack-stolen-code/107544416)
- [The Hacker News：Google Confirms Hackers Stole Gemini 4 AI Model Code](https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html)
- [BleepingComputer：Google confirms hackers stole Gemini 4 AI model code](https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/)
- [HuffPost（路透）：Google Says Hacker Stole Code Of Two Gemini AI Models](https://www.huffpost.com/entry/google-says-hacker-stole-code-of-two-gemini-ai-models-in-data-breach_n_6b33c964e4b01dd576d7e305)
- [Al Jazeera：Singapore charges Megaspeed](https://www.aljazeera.com/economy/2026/12/28/singapore-charges-megaspeed-with-illegally-transferring-nvidia-chips)
- [SiliconANGLE：Singapore charges Megaspeed over Nvidia server shipments](https://siliconangle.com/2026/12/28/singapore-charges-megaspeed-over-nvidia-server-shipments/)
- [NPR：Singapore charges Megaspeed](https://www.npr.org/2026/12/28/nx-s1-6093808/singapore-megaspeed-nvidia-chips)
- [The Star：Trump lets China AI chip curbs become law](https://www.thestar.com.my/business/business-news/2026/12/29/trump-lets-china-ai-chip-curbs-become-law)
- [SCMP：US chip bill targets China's open-weight AI models](https://scmp.com/tech/tech-war/article/3379673/us-chip-bill-targets-chinas-open-weight-ai-models-can-washington-curb-their-rise)
- [iThome：AI代理網攻波及臺灣十餘家企業](https://www.ithome.com.tw/news/180535)

---

> 這份快報由 AI 根據上方引用來源整理，每日 08:00 自動發佈。