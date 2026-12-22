---
title: "人形機器人學會「自我糾錯」？UBTECH新框架把抓取成功率衝上44%"
date: 2026-12-22T09:00:00+08:00
description: "UBTECH機器人自我糾錯機制大躍進、DeepSeek多晶片訓練曝光、Google Gemini代理人全球上線"
tags: ["physical-ai", "ai-agent", "ubtech", "deepseek"]
glossary_term: "遞迴自我改進（RSI）"
draft: false
---

## 30秒看重點

- 中國人形機器人廠商優必選（UBTECH）本週二（2026.12.20）發表新框架 Thinker-RSI，讓機器人具備「自我檢查、即時糾錯」的能力，實機測試中抓取放置成功率從6%跳升到44%
- 中國AI新創DeepSeek本週一（2026.12.15）釋出新版模型，技術報告首度證實同時使用Nvidia與華為昇騰晶片訓練，凸顯中國業者在晶片供應上的兩手策略
- Google自上週五（2026.12.11）起在全球陸續推出企業版Gemini代理人，匯入具備獨立身分的團隊「minis」機制，企業客戶需開始思考代理人的身分治理與廠商依賴問題
- GitHub熱門榜上，標準化AI代理人與前端溝通的開源協議 AG-UI 持續吸引關注，累積星數已突破2.3萬

## 人形機器人真的學會「邊做邊檢查」了嗎？

優必選（UBTECH）本週二（2026.12.20）發表了一套名為Thinker-RSI的全身控制框架，核心概念是把「遞迴自我改進」（Recursive Self-Improvement, RSI）的機制搬進人形機器人的實體操作中。

> **名詞小教室**：遞迴自我改進（RSI）指系統透過不斷檢視自己執行的結果、修正規則與策略，讓下一輪表現比上一輪更好的迴圈機制。放在機器人身上，白話講就是機器人不只是照表操課，還會「邊做邊想哪裡做錯了」，然後當場調整動作。

根據公開的技術報告與多家媒體報導，
UBTECH推出了Thinker-RSI，這是一個使用世界模型預測與多模態記憶的人形機器人自我改進框架，Walker C1機器人的抓取放置成功率從6%提升到44%
。更具體地說，
在Walker C1人形機器人上，UBTECH回報抓取放置的成功率，從只靠技能與控制模組時的50次試驗中3次成功，提升到加入S2檢查層協調後的50次試驗中22次成功，其中22次成功裡有10次涉及試驗過程中的「補救」，意味著機器人注意到錯誤並在試驗結束前自行修正
。另一款服務型機器人Cruzr S2也有亮眼表現，
一臺Cruzr S2機器人從不同起始位置出發，完成了20次導覽與工件放置測試中的17次
。

技術架構上，
負責檢查與修正策略的「Harness RSI」會不斷精煉判斷標準與補救策略，而「Policy RSI」則用已驗證的子任務片段訓練S1層的技能；在預測環節，Thinker-RSI使用UBTECH的Thinker-WM世界模型以「動作轉影片」模式運作，一個VLA模型先提出候選動作，Thinker-WM把每個候選動作轉成六個時間點的預測畫面，再由S2層代理人選擇動作並決定執行幾步後再次檢查
。

不過這套系統目前仍停留在實驗室驗證階段。正如一篇追蹤報導所提醒的，
UBTECH並未公佈價格、開放釋出時間或客戶匯入時程，所有資料都來自UBTECH自家任務、在自家機器人上測得
，換句話說，44%這個數字雖然令人振奮，但試驗次數仍偏少（10到50次不等），獨立第三方尚未驗證，實際量產場景能否維持這樣的進步幅度仍是未知數。

## DeepSeek新模型同時用上Nvidia與華為晶片，透露了什麼訊號？

在生成式AI戰線上，本週稍早最值得關注的動態來自DeepSeek。根據報導，
中國的DeepSeek在上週一（2026.12.15）發布了V4.1-Flash-1214，這是該公司首次於今年9月釋出的模型的第二次更新版本，任何人都可以下載其模型權重；在更新日誌中，該公司表示這個模型是同時用Nvidia晶片與華為昇騰950DT處理器訓練的
。值得注意的是，
DeepSeek並未透露兩種晶片各自在訓練過程中分擔了多少工作量，或是在哪個訓練階段使用了哪種晶片
。

這則訊息之所以重要，不只是因為又一個新模型問世，而是它罕見地證實了中國AI業者在晶片供應上採取「雙軌並行」的現實策略——一邊盡可能取得美系晶片，一邊同步投入本土供應鏈的訓練驗證，為未來可能更嚴格的出口管制預留後路。

同一週，全球AI基礎建設的資金壓力也持續浮上檯面。另一份追蹤報導指出，
Interconnects的Nathan Lambert在上週六（2026.12.19）撰文指出，這類政策會把知識集中在單一公司手上，並促使研究人員轉向開放模型；同一週，DeepSeek釋出了具開放權重的V4.1-Flash-1214，並表示已改善該模型在AI開發工作上的能力，包括為華為昇騰晶片撰寫核心運算程式（kernel）
。這顯示開放模型與晶片自主化，正逐漸變成同一條敘事線上的兩端。

## Google的企業版Gemini代理人,要怎麼管控「誰能做什麼」？

AI Agent應用的戰場這幾週明顯從「展示能力」轉向「企業怎麼管理代理人許可權」。根據追蹤報導，
Google從上週五（2026.12.11）開始在全球推出企業版Gemini代理人，匯入具備獨立身分的團隊「minis」機制與多廠商模型支援，企業買家現在必須在代理人身分、存取範圍與廠商集中度之間做出抉擇，因為這家雲端巨頭把一個通用型工作代理人和對手實驗室的模型捆綁在一起推出
。

這個「minis」設計其實呼應了近期企業AI治理圈最熱門的議題：當越來越多代理人可以自主執行任務、串接企業內部系統時，「這個代理人到底是誰、能做什麼、出錯了誰負責」變成比模型能力本身更迫切的問題。同一份追蹤也提到，
Salesforce同樣宣佈了Agent Identity與Agent Memory功能（身分功能已於12月8日正式上線），讓代理人擁有獨立身分、範圍受限的存取權，以及共享且受治理的業務記憶，使多個代理人能一致地學習與行動，同時保留許可權與稽核紀錄
。

這股治理壓力也來自監管端。
紐約州金融服務署於12月3日發布了一份關於消費者導向代理式AI的資訊徵詢，詢問企業如何區分代理人行動與人類行動、授權如何被擷取與傳遞，以及誰能停止未經授權的代理人操作，回覆期限訂在2027年2月16日
。換句話說，各家科技巨頭一邊搶著把代理人塞進企業工作流程，一邊也被迫同步補上身分治理與稽核機制，這兩件事正在同步發生。

## 編輯觀點

把這三則新聞擺在一起看,其實呈現的是同一個產業階段的不同切面。UBTECH的故事講的是「демо到量產」這條老路——實驗室裡6%跳到44%聽起來很猛,但試驗次數就那麼十幾二十次,而且全部是廠商自己測、自己報告的數字。這種情境做系統整合或接案開發的人應該不陌生:POC階段數字漂亮,真正要簽SLA、要讓客戶驗收的時候,才是另一場硬仗。

DeepSeek同時用Nvidia和華為晶片訓練模型這件事,表面上是個技術細節,但其實更像是一種風險管理的訊號。不要把雞蛋放在同一個籃子裡,這句話放在晶片採購上同樣成立,只是過去大家比較少看到業者這麼直白地在更新日誌裡寫出來。

Google和Salesforce同時在補代理人的身分治理機制,這點我覺得反而是整個AI Agent產業裡比較務實的進展。畢竟代理人如果連「誰授權的、出事誰負責」都講不清楚,再厲害的自動化也只是把風險往後延而已。這三則新聞合起來看,方向其實很一致:大家都在從「能不能做到」轉向「能不能穩定、可控地做到」,這才是真正決定這些技術能不能走出demo階段的關鍵。

## 臺灣視角

對臺灣供應鏈而言,UBTECH這類人形機器人若真的走向量產,背後牽動的感測器、致動器、精密機構零元件,仍有臺廠切入的空間,但前提是這些廠商必須先透過比demo嚴格得多的可靠度驗證門檻。而DeepSeek同時使用Nvidia與華為晶片訓練模型的案例,也提醒臺灣的AI系統整合商與方案商,未來在幫客戶規劃算力採購時,「單一供應商依賴」的風險評估會越來越重要,尤其是服務跨境客戶、牽涉地緣政治敏感領域的專案。

至於Google與Salesforce在代理人身分治理上的佈局,對臺灣企業匯入AI Agent也有直接參考價值——在還沒有明確法規要求之前,先把代理人的許可權範圍、操作紀錄這些基本治理機製做起來,會比事後補救省事得多。

## 明天值得關注

接下來幾天值得留意的,是UBTECH後續是否會公佈更大規模、第三方可驗證的實機測試資料,畢竟目前的44%成功率仍停留在小樣本的廠商自測階段；同時,隨著DeepSeek公開承認混用晶片訓練,後續是否有更多中國AI業者跟進揭露類似的供應鏈細節，也值得持續追蹤，這可能牽動外界對出口管制實際執行力道的判斷。

## 今日 GitHub Trend

**[ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui)** — 累積約23,488顆星（12月21日單日+57顆），是一套標準化AI代理人與前端應用程式溝通方式的開源協議。根據GitHub官方頁面，
這個專案累積23.3k顆星，其1.0版本已經凍結規格並以JSON Schema為基礎，TypeScript、Python與.NET的SDK都由此規格產生，並向下相容，0.x版本的代理人可以與1.0版本的客戶端互通，反之亦然
。這套協議近期持續有新版本釋出，
根據其README說明，AG-UI已被Google、Microsoft、Amazon與Oracle採用，並內建於多數代理人框架中，列出的合作夥伴包括LangChain與CrewAI，並內建支援Microsoft Agent Framework、Google ADK、Google Antigravity、AWS Strands Agents等多套框架
，與本篇報導的Google企業版Gemini代理人上線趨勢相互呼應，值得持續觀察其在企業代理人生態系中的角色。

## 常見問題 FAQ

### UBTECH的Thinker-RSI和一般的機器人控制系統有什麼不同？
一般的機器人控制系統多半是「照表操課」——照既定的技能與控制指令執行動作，一旦中途出錯通常需要重新開始整個任務。而Thinker-RSI的特點在於，
系統會由VLA模型提出候選動作，世界模型預測未來畫面，再由檢查層代理人決定動作並判斷何時需要重新檢查，實測中UBTECH回報加入S2代理人排程與線上糾錯後，抓取放置成功率從6%提升到44%
，也就是機器人能在任務執行途中自行發現並修正錯誤，而不必整個重來。

### DeepSeek用華為昇騰晶片訓練模型,代表中國晶片已經能取代Nvidia了嗎？
目前還不能這樣下結論。
DeepSeek雖然在V4.1-Flash-1214的更新日誌中表示模型是同時用Nvidia晶片與華為昇騰950DT處理器訓練的，但並未說明兩種晶片各自負責了多少工作量，或是在訓練的哪個階段分別使用哪種晶片
，因此這比較像是風險分散的供應鏈策略，而非華為晶片已經能完全取代Nvidia的證據。

### 企業匯入Gemini代理人需要注意什麼？
根據追蹤報導，
企業買家需要在代理人身分、存取範圍與廠商集中度之間做出抉擇，因為Google把通用型工作代理人和多家對手實驗室的模型捆綁在一起推出
，建議企業在匯入前，先確認代理人的許可權範圍是否可以依部門、任務型別做細緻區分，並建立操作紀錄與稽核機制，避免代理人取得超出實際需求的系統存取權。

## 來源連結
- [Daily Physical AI Signal: A Checking Layer Lifted a Humanoid](https://kenhuangus.substack.com/p/daily-physical-ai-signal-a-checking)
- [UBTECH Unveils Thinker-RSI Self-Improving Framework](https://pandaily.com/ubtech-thinker-rsi-self-improving-humanoid-robot-framework)
- [UBTECH's Thinker-RSI lifts humanoid pick-and-place success from 6% to 44%](https://news.lavx.hu/article/ubtech-s-thinker-rsi-lifts-humanoid-pick-and-place-success-from-6-to-44)
- [AI Weekly Update: Week Ending December 20, 2026](https://badgoodbetter.substack.com/p/ai-weekly-update-week-ending-december-671)
- [Weekly Technology Digest, December 19, 2026](https://newsletter.guruchahal.com/p/weekly-technology-digest-december-55a)
- [Enterprise AI and Agents - Laurenceo Intelligence](https://www.laurenceo.com/intelligence/coverage/enterprise-ai-and-agents)
- [Human-AI Synergy Agentic AI News - Week Ending 2026-12-08](https://aiagentstore.ai/ai-agent-news/topic/human-ai-synergy/2026-12-08)
- [AG-UI Protocol 1.0: 31 Events, 22k Stars](https://explainx.ai/blog/ag-ui-protocol-1-0-agent-user-interaction-copilotkit-github-trending-guide-2026)
- [ag-ui-protocol/ag-ui GitHub](https://github.com/ag-ui-protocol/ag-ui)

---

> 這份快報由 AI 根據上方引用來源整理，每日 08:00 自動釋出。