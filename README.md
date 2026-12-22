# 10 張收據丟給 Gemini，約 1 分鐘變成記帳表（附提示詞和實測錯誤）

> Turn receipt photos into an expense table with free Google Gemini: copy-paste prompts, 11 test photos with known answers, 5 logged runs, and a script that scores the result.

拍收據、貼一句提示詞，Gemini 就會列出日期、店名、金額、付款方式，還能匯出到 Google 試算表。免費帳號就能做。

![第一關：10 張分開上傳，全部整理成表格](screenshots/03_ten_photos_table.jpg)

## 3 步驟照著做

1. 打開 [gemini.google.com](https://gemini.google.com)，按 **＋** 上傳收據照片。**一張收據拍一張**，不要全部攤在桌上只拍一張。
2. 貼上 [`prompts/B_rules.txt`](prompts/B_rules.txt)，送出。
3. 核對總計，再按表格左下角的 **⋯ → 匯出到試算表**。

想先練習，可以直接用 [`receipts/`](receipts) 裡的示範收據（店家和內容都是虛構的）。

## 我們實測的結果

2026-12-22，Gemini 網頁版、免費帳號、模型選「自動」。每列是一個全新對話，共 5 次。

| 測試 | 提示詞 | 日期・店名・金額・幣別・付款 | 收據單號 | 小計加總 |
|---|---|---|---|---|
| 10 張分開上傳 | 一句話 | 50／50 對 | 10 對、0 錯 | 對 |
| 10 張拍成一張 第 1 次 | 一句話 | 45／45 對 | 4 對、**3 錯**、1 沒讀出來 | **錯** |
| 10 張拍成一張 第 2 次 | 一句話 | 45／45 對 | 5 對、**2 錯**、1 沒讀出來 | 對 |
| 10 張拍成一張 第 1 次 | 規則版 | 45／45 對 | 5 對、**2 錯**、1 沒讀出來 | 對 |
| 10 張拍成一張 第 2 次 | 規則版 | 45／45 對 | 5 對、**2 錯**、1 沒讀出來 | 對 |

（第二關扣掉 1 張重複收據，以 9 家店計分；其中 1 家的收據本來就沒有單號。）

故意放的陷阱，它都處理對了：民國年換算、折扣、退貨、收現和找零、大寫數字「陸佰參拾捌元整」、日圓、上下顛倒、重複的收據、合計印錯 10 元，還有日期被撕掉時寫「無法辨識」，沒有亂猜。

## 踩到的坑和解法

| 狀況 | 怎麼辦 |
|---|---|
| **單號會讀錯**：27611 變成 27811，52445 變成 32445，有一次完全沒提醒 | 一張收據拍一張。要用單號對帳或報帳，請自己核對 |
| **小計算錯**：現金應該是 2,002，它寫 2,182，四個小計加起來跟自己的總計對不上 | 用規則版，要求每個小計寫出算式再驗算（跑 2 次都對） |
| 品名會猜：資料夾變成便利貼、燈泡變成電池 | 品名只當參考 |
| 叫它「不確定就標出來」，第 1 次幾乎每一列都標，第 2 次卻漏標真正錯的那一個 | 不能只看它標的地方 |

⚠️ Gemini 畫面上寫著：對話內容會經過審查，並用於訓練 AI。真的收據上如果有姓名、卡號、統編、載具，請先遮住再上傳。

次數很少，照片也是程式畫的示範收據，不代表你的收據會有一樣的正確率。匯出試算表只確認到「已建立新試算表」。

## 檔案

| 位置 | 內容 |
|---|---|
| [`prompts/`](prompts) | 一句話版 A、規則版 B |
| [`receipts/`](receipts) | 10 張示範收據和 1 張「全部拍在一起」 |
| [`truth.csv`](truth.csv)、[`truth_hard.csv`](truth_hard.csv) | 標準答案 |
| [`results/`](results) | 5 次的結果 |
| [`screenshots/`](screenshots) | 每一步的完整畫面 |
| `check.py` | 自動對分：`python check.py` |
| `make_receipts.py`、`make_hard.py` | 重新產生收據（Windows，需要 Pillow 和 numpy） |

換成你的結果來對分：`python check.py 我的結果.csv --hard`

## 影片教學

5 分鐘完整教學（2026-12-23 14:00 公開）：https://youtu.be/Ea0eRFkvzxw

頻道：[EmilyDuet](https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ)

授權：[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hant)。可以分享和修改，請標示 EmilyDuet 並附上本專案連結；不可以商業使用。Gemini 是 Google 的商標，本專案和 Google 無關。
