---
title: "人形機器人量產熱潮降溫？Kawasaki執行長潑冷水，AI代理治理與中國監管同步收緊"
date: 2026-12-28T09:00:00+08:00
description: "Kawasaki執行長質疑人形機器人量產價值，企業AI代理治理風險浮現，中國揪出逾200個未達標AI服務"
tags: ["physical-ai", "ai-agent", "ai-policy", "humanoid-robot"]
glossary_term: "具身智慧（Physical AI）"
draft: false
---

## 30秒看重點
- 日本重工業巨頭Kawasaki Heavy Industries執行長在接受《金融時報》專訪時表示，美中兩國競相把人形機器人送上量產線「幾乎毫無意義」(專訪於2026年12月27日刊出)，對這波具身智慧熱潮提出罕見的業界內部質疑。
- 同一時間，中國的X-Humanoid在2026年12月19日公開「機器人組裝機器人」產線展示，小鵬汽車也維持2027年1月量產人形機器人IRON的時程，顯示市場端仍持續加碼投入。
- 企業匯入AI代理（AI Agent）正從「能不能用」轉向「出事能不能及時關掉」，Salesforce、AWS、HPE在12月初陸續把身分治理與稽核機製做進產品，但同期一份調查指出，近八成企業撤銷一個遭入侵代理的許可權要花超過一小時，甚至做不到。
- 中國公安部網路安全域性公佈2026年度稽查結果：逾200個已完成備案的AI服務未落實分級保護認證，逾六成受查企業在訓練資料來源、標註或使用上有問題(公佈於2026年12月6日)。

## 人形機器人量產大躍進，還是「幾乎毫無意義」的競賽？


Kawasaki Heavy Industries執行長橋本康彥向《金融時報》表示，美中兩國競相把人形機器人送上工廠量產線這件事「幾乎毫無意義」，他認為機器人動作看起來厲害不代表真的有實用能力，通用型機器人也無法勝過為單一任務打造的專用機械
。
他舉出Kawasaki自家可攀爬船體進行焊接與噴漆的四腳磁吸機器人為反例，顯示這家日本機器人大廠正把重心從人形機器人形態上移開
。

批評者隨即指出反例：BMW已經讓Figure AI的Figure 02人形機器人參與超過3萬輛BMW X3的生產線作業。不過橋本康彥的論點其實是針對產線經濟效益，而非外型是否像人。他也不是全盤看衰——
他同時承認中國的機器人開發商已經達到相當高的技術水準，投入的資金與工程師規模是其他國家都比不上的
。值得玩味的是，
根據Counterpoint Research的統計，2026年上半年出貨的人形機器人當中，只有13%真正用在製造業
，這個數字某種程度上佐證了橋本康彥的懷疑。

> **名詞小教室**：具身智慧（Physical AI）指的是把AI模型裝進會動的實體機器（機器人、機械手臂、自駕載具等），讓AI不只能「講話」，還能「動手」感知與操作真實世界。人形機器人只是具身智慧的其中一種外型選擇，重點其實在於這個身體能不能真的把工作做好、做得划算。

與此同時，市場的下注動作並沒有停。
北京的X-Humanoid公司在2026年12月19日公開了一條展示「機器人組裝機器人」的產線，由人形機器人天工（Tiangong 3.0）被另一台機器人TianYi組裝，並同步宣佈未來五年投入30億人民幣擴大機器人生態系
。
小鵬汽車則在2026年12月3日的AI Day上宣佈，旗下人形機器人IRON的硬體量產將從2027年1月開始
。一邊是老牌工業機器人廠的保留態度，一邊是新進者加碼投入的時程表，這場「量產之爭」顯然還沒有定論。

## 當AI代理「失控」要多久才能關掉？企業治理拼圖正在成形

AI Agent（AI代理）從年初的概念驗證，到年底已經鋪進許多企業的日常流程，但隨之而來的，是「代理做錯事該怎麼緊急喊停」的治理問題，這在12月初密集浮上檯面。
Salesforce在2026年12月3日公佈的檔案與產品指引中，針對透過Headless Toolkit的代理註冊訂出具體時程與規則：個人代理預計在12月8日正式全面上線，且Salesforce要求所有代理完成身分註冊，並訂出什麼才算是一次「代理動作」（標準版與進階版），在30天的通知期後會透過Flex Credits計費
。


惠普企業（HPE）同樣在2026年12月3日發布Marvis代理治理框架與一系列支援代理的網路產品，把它定位為一個能挑選專用代理技能、驗證結果並治理行動的編排與政策層，同時配上可還原代理誤動作的Zerto備援整合工具，以及用來預算與預測AI用量的工具
。
AWS則在同月1日的re:Invent大會上預告Greenlight，一套能把自然語言寫成的政策轉換成固定規則、在代理動作執行前於外部強制檢查的自動推理引擎，並持續透過Bedrock AgentCore推動代理身分與預算控管
。

這些治理工具之所以密集出現，背後有明確的風險誘因。
RSA在其《2027 ID IQ報告》中指出，78.6%受訪企業至少需要一小時才能撤銷一個遭入侵代理的存取許可權，甚至完全無法撤銷
。換句話說，企業匯入代理的速度，已經明顯超前了「出事能不能立刻關掉」的治理能力——這正是前述這批身分、稽核、自動推理工具想補上的缺口。

## 中國監管出手：逾200個AI服務被揪出「掛牌營業但沒做安檢」

在國內監管層面，
中國公安部網路安全域性在2026年12月6日透過官方微信公佈，2026年度組織地方公安網路安全部門，對已完成備案登記的AI大模型與相關服務進行稽查
。
結果發現，受稽查的AI公司中有超過六成在訓練資料的來源、標註或使用上存在問題，另外有逾200個AI服務未落實中國的網路安全分級保護制度（俗稱「等保」）
。
公安部還點出一個具體案例：某頭部模型開發商底下，有外部供應商在開發商不知情、未受監督的情況下，自行管理外包資料標註人員的資格與訓練流程
。

> **名詞小教室**：MLPS多級保護方案（中國俗稱「等保」）是中國針對資訊系統的網路安全分級認證制度，依系統重要性與風險程度分級，業者須完成評估、定級與備案才算合規。這次公安部稽查的重點，就是許多AI服務雖然完成了「大模型備案」，卻沒有另外把應用層的資安等保做完整。


公安部也特別強調，企業如果是在別人已經備案的模型基礎上，對外提供公開的AI服務，仍必須以服務提供者的身分自行完成註冊與安全評估，不能用模型開發商的備案來頂替
——這等於是把監管責任從底層模型，往上延伸到每一個應用層的服務商。

值得一提的是，幾乎在同一週，美中晶片出口管制這條我們持續追蹤的主線也出現了新轉折：國會透過限制AI晶片出口的法案之後，
川普在2026年12月28日表示他不會簽署這項限制AI晶片出口的法案，但也鬆口說會讓這項法案自動成為法律
。
這項法案是美國國會在2026年12月22日透過的，目的是升級對中國的出口限制、進一步箝制中國取得先進電腦晶片的管道
。跟先前報導「國會表決透過」不同的是，這次的焦點轉移到行政部門是否簽署、以及簽署與否會不會影響法案效力，是這起晶片出口管制風波的最新一章。

## 編輯觀點

把這幾則新聞放在一起看，其實有一個共通的畫面：不管是人形機器人、AI代理，還是生成式AI應用，整個產業都正在從「展示能做什麼」切換到「出了問題誰負責、能不能馬上處理」的階段。這種轉換過程，很像接案開發裡demo做完之後要上線維運的那一刻——demo可以用指令碼跑一遍完美流程，但上線後要面對的是各種邊界情況、突發狀況，以及「半夜出包要怎麼緊急關閉服務」這種現實問題。

Kawasaki執行長的發言之所以值得玩味，不是因為他否定了具身智慧的方向，而是他點出了一個經典議題：工程圈很容易被「做得到」的展示震撼，卻忽略「做得划算、做得穩定」才是真正決定能不能量產的關鍵。同樣的邏輯放到AI代理治理上也成立——各家廠商過去兩年比的是誰的代理更聰明、能自動完成更多工作，但現在比的是誰能在代理出錯時第一時間喊停。中國監管單位的稽查報告也呼應了這個轉向：合規這件事,原本大家以為「母模型備案過就沒事」，現在才發現每一層應用都要自己扛責任，這跟系統整合專案裡常說的「底層框架沒問題，不代表你接上去的客製功能也沒問題」其實是同一個道理。

## 台灣視角

這幾則新聞對台灣供應鏈來說，意涵各有不同。人形機器人這條線，台灣廠商這幾個月已經在機構件、感測元件、精密馬達等環節頻繁被點名切入供應鏈，Kawasaki執行長的質疑若真的讓市場重新評估人形機器人的商業化速度，對這些正在卡位的台灣零元件廠而言，可能意味著訂單放量的時間表需要更保守看待，不宜單純以展示案例或意向備忘錄作為營收認列的依據。

AI代理治理這塊，對台灣做企業系統整合、數位轉型顧問的團隊反而是個提醒：客戶匯入AI代理時，光談「能自動化多少流程」已經不夠，接下來勢必會被問到身分許可權管理、異常行為稽核、緊急撤權機制等問題，這些原本屬於資安顧問的範疇，未來很可能會被打包進AI匯入專案的驗收標準裡。至於中國的監管動態，對台灣業者的直接意涵較有限，但如果有產品或服務透過合作夥伴間接進入中國市場，備案與分級保護的合規要求值得事先了解，避免母公司備案被誤認為涵蓋了應用層的合規義務。

## 明天值得關注

晶片出口法案在行政部門與國會之間的角力還沒落幕，川普「不簽署但讓它自動生效」的說法本身就帶有程式上的模糊空間，接下來幾天值得留意這項法案最終是否真的會生效、生效後的實際執行細節，以及中國是否會如先前警告的那樣祭出反制措施。另外，人形機器人這條戰線上，Kawasaki執行長的發言很可能引來其他機器人廠商或人形機器人新創的公開回應，這種業界內部的意見分歧未來幾週可能會持續延燒，值得觀察是否有更多傳統工業機器人廠加入「唱衰」陣營，或是有新的量產實績出來反駁。

## 今日 GitHub Trend

**[anthropics/claude-code-action](https://github.com/anthropics/claude-code-action)** — 截至2026年12月26日已累積約10,857顆星，近一週內持續出現在GitHub Trending Daily榜單上，單週新增星數達數十顆的成長幅度。
這是Anthropic官方推出的GitHub Action，把Claude Code直接接進GitHub的PR與issue流程，開發者只要在留言中標記@claude，它就能審查程式碼、修復錯誤、並直接提交commit
。這個專案很貼切地呼應了今天AI代理治理的主題——它本身就是一個會直接動手改程式碼、推送commit的自動化代理，團隊匯入時同樣得想清楚許可權範圍該怎麼設定，才不會變成「出事關不掉」的那種代理。

## 常見問題 FAQ

### Kawasaki執行長是不是完全否定人形機器人？
不是。他本人的公司Kawasaki從2015年就在開發名為Kaleido的人形機器人，主要鎖定救災等場景，他也承認晶片廠與車廠對人形機器人在維護保養工作上有興趣。他質疑的是「把通用型人形機器人大量投入量產線，取代為單一任務設計的專用機械」這個商業邏輯，而不是人形機器人這個技術路線本身。

### AI代理的「身分治理」具體在管什麼？
簡單說，就是把過去管理「服務帳號」的一套概念（誰能建立、能做什麼、怎麼稽核、怎麼收回許可權）搬到AI代理身上。由於代理可能同時讀取多個系統、擁有共享記憶與永續性的工作空間，傳統的帳號管理方式不一定夠用，這也是Salesforce、AWS、HPE這類廠商在12月初密集推出對應工具的原因。

### 中國這次公佈的稽查結果，對台灣企業有沒有直接影響？
如果台灣企業沒有直接在中國境內提供AI服務，影響相對有限。但若透過代理商、合作夥伴或母子公司關係間接在中國市場提供AI相關功能，就需要留意中國要求「應用層服務也要自行完成備案與分級保護，不能只靠底層模型的備案」這項原則，避免合規責任被低估。

## 來源連結
- [Kawasaki Heavy CEO Calls Humanoid Robots 'Almost Meaningless' for Factory Mass Production](https://aiweekly.co/alerts/kawasaki-heavy-ceo-calls-humanoid-robots-almost-meaningless-for-factory-mass)
- [Kawasaki's chief executive calls humanoids 'almost meaningless' for factory mass production](https://businessupturn.com/technology/kawasakis-chief-executive-calls-humanoids-almost-meaningless-for-factory-mass-production/)
- [Kawasaki CEO calls humanoid robots almost meaningless for mass production](https://startupfortune.com/kawasaki-ceo-calls-humanoid-robots-almost-meaningless-for-mass-production/)
- [Kawasaki's CEO calls factory humanoids almost meaningless, yet Kawasaki builds one](https://www.martincid.com/technology-sv/kawasaki-ceo-humanoid-robots-almost-meaningless-mass-production-kaleido/)
- [Robotics and physical AI news, 2026 · Why Humanoid?](https://whyhumanoid.com/news/2026/)
- [Autonomous & Robotics Watch: December 8, 2026](https://www.thecodew.com/2026/12/autonomous-robotics-watch-december-8.html)
- [Workforce Impact Agentic AI News - Week Ending 2026-12-08](https://aiagentstore.ai/ai-agent-news/topic/workforce-impact-business-side/2026-12-08/detailed)
- [Business Automation Agentic AI News - Week Ending 2026-12-08](https://aiagentstore.ai/ai-agent-news/topic/business-automation/2026-12-08/detailed)
- [Daily AI Agent News - December 8, 2026](https://aiagentstore.ai/ai-agent-news/daily/2026-12-08)
- [China's Police Find AI Data Problems at Over 60% of Firms](https://fourweekmba.com/ai-chinas-police-find-ai-data-problems-at-over-60-of-firms/)
- [China police say over 60% of inspected firms had AI data problems](https://ai.info/news/china-police-ai-training-data-inspections)
- [China's police cyber-security bureau flags training-data gaps at over 60% of AI firms](https://news.aibase.com/flash/695809142984051587)
- [China Police Say AI Apps Built on Registered Models Still Need Own Approval](https://agentlocker.ai/news/china-police-say-ai-apps-built-on-registered-models-still-need-own-approval)
- [China warns of countermeasures if U.S. proceeds with AI export controls](https://www.pbs.org/newshour/world/china-warns-of-countermeasures-if-u-s-proceeds-with-ai-export-controls)
- [AI news for December 28, 2026: 2 updates](https://daily.rclabs.in/day/2026-12-28)
- [anthropics/claude-code-action — GitHub Trending 統計](https://trendoday.com/github/repo/anthropics/claude-code-action)
- [Anthropic's Claude Code Action Hits 8K Stars Automating GitHub Pull Requests](https://alphasignal.ai/news/anthropic-s-claude-code-action-hits-8k-stars-automating-github-pull-requests)

---

> 這份快報由 AI 根據上方引用來源整理，每日 08:00 自動釋出。