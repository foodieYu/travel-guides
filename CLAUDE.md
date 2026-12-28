# travel-guides：給 Claude 的工作說明

這個 repo 是 Yu 的旅行網站合集，用 GitHub Pages 發布：
- 目錄頁：https://foodieyu.github.io/travel-guides/ （要密碼，只給 Yu 自己看；各旅程網站不鎖）
- 部署：GitHub Pages，`main` 分支、根目錄（`/`）。推上去後約 1–2 分鐘生效。`.nojekyll` 要保留。

Yu 每趟旅行通常會做兩樣東西：
1. **旅遊網站**（這個 repo）：手機上看，放導航、店家連結、詳細介紹。
2. **Canva 列印手冊**：紙本，放總覽，離線可看。手冊上的 QR code 連到網站對應的天數（例如 `kyushu-2026/#day-3`）。

兩者都以該次旅行的「定案行程」為唯一依據（存在 Claude 專案文件裡）。行程有改，先改定案行程，再同步網站與手冊。

**Yu 多半自由行**，很少跟團。不要假設有旅行社行程、領隊或團餐；九州那次是少數的跟團例外。

---

## 資料夾結構

```
/
├─ index.html          旅行目錄頁（每趟旅行一張卡片，奶茶色系）
├─ README.md           旅行清單表格（新增旅行要加一列）
├─ .nojekyll
├─ kyushu-2026/        九州五日行程手冊（跟團），單一 HTML 檔
├─ seoul-2027/        首爾龍平六日：地圖＋每日行程＋選店（資料在 trip.js，版面在 index.html）
└─ hongkong-2026/      香港美食地圖：從 Google 試算表讀資料（另一種類型，見下方）
```

### 新增一趟旅行
1. 建立資料夾 `<地點>-<年份>/`（英文小寫、用連字號，例如 `tokyo-2027/`），主頁是 `index.html`。
2. 根目錄 `index.html` 是加密後的檔案，不要直接改。原始檔和金鑰在 Claude 專案文件「旅行目錄頁 原始檔」；取出後加一張卡片，再跑 `python3 tools/lock_index.py 原始檔.html 金鑰檔.json`（密碼不變），並更新專案文件。原始檔、金鑰、密碼都不要放進 repo。徽章格式統一為「年份＋月份」（例：`2026` / `11月`）。
3. 在 `README.md` 的表格加一列。
4. 已經分享出去的網址不要改（資料夾不要改名）。

---

## 設計規則

- **手機優先**：單欄、按鈕觸控區至少 44px、不能出現水平捲動。
- **頂部固定導覽列**：`position: fixed`，用 `padding-top: env(safe-area-inset-top)` 貼合瀏海/動態島，`<meta name="viewport" content="... viewport-fit=cover">`，`theme-color` 設成導覽列顏色，不能有白邊。
- **分頁**：「每日行程／美食特搜／實用資訊」三個主分頁；每日行程下有 Day 子頁籤，一次只顯示一天。每個分頁有自己的網址（`#day-3`、`#food`、`#info`）。
- **配色跟著該次的 Canva 手冊**，讓網站和手冊看起來是同一套。沒有手冊時預設奶茶色系：奶茶 `#B08E6B`、奶油白 `#FDFBF7`、深咖啡 `#5C4033`、焦糖 `#C8823C`。
- **避免大面積深色背景或照片壓在文字上**（Yu 明確不喜歡，重點會被蓋掉）。
- Yu 對九州版不太滿意，希望**更好看、更人性化**。新網站不要直接複製九州版：先提出 2–3 個改版方向讓 Yu 挑，再動手。

---

## 內容與查證規則（重要）

- **營業時間、地址、公休日**都要查證，並對照「那一天是星期幾、人在哪個城市」。有衝突就寫在卡片上（`warn` 欄位），並主動告訴 Yu。實例：小金ちゃん週四公休，剛好排在週四；ながおか在福岡，Yu 想排的那天人在熊本。
- 查不到就說查不到，不要猜。
- **景點照片只用標記拍攝地點的實拍照**：
  - Unsplash：照片頁面要有地點標記。
  - Wikimedia Commons：用 `https://commons.wikimedia.org/wiki/Special:FilePath/<檔名>?width=900` 嵌入，並標出作者與授權（CC BY / CC BY-SA 必須標示）。
  - 找不到實拍：用鄰近地點的照片，在圖上註明實際拍的是哪裡（例：「鶴屋百貨店外觀（熊本熊廣場在東館 1F）」）。
  - 料理照片通常找不到店家實拍，標「料理示意圖（非店家實拍）」。
  - 上線後要用瀏覽器實際看過每張照片，確認地點相符、都載入得出來。
- **連結**：
  - Google Maps 導航：`https://www.google.com/maps/dir/?api=1&travelmode=driving&destination=<查詢字>`
  - Google Maps 搜尋（美食用）：`https://www.google.com/maps/search/?api=1&query=<查詢字>`
  - Yu 給的 IG／Threads 連結要直接放進該店的按鈕（`igLink`），並去掉網址後面的追蹤參數。沒給才用 hashtag 頁 `https://www.instagram.com/explore/tags/<tag>/`。
  - Threads 搜尋：`https://www.threads.com/search?q=<查詢字>&serp_type=default`
  - **Tabelog 一定要連到店家頁面**（例：`https://tabelog.com/kumamoto/A4301/A430101/43000307/`），不能用搜尋連結（搜尋連結進不去店家）。沒有單一店家頁的（例如整條屋台街）就連 Tabelog 的精選文章。
- **隱私**：網站是公開的，不放領隊、導遊或任何個人的電話、LINE。急難救助專線這類公開電話可以放。飯店電話可以放。

---

## kyushu-2026/index.html 的結構

單一 HTML 檔（約 90KB），CSS、JS 都寫在檔案裡，沒有建置流程，直接改這個檔案就好。主要資料區塊（在 `<script>` 裡）：

| 常數 | 內容 |
|---|---|
| `DAYS` | 每天的日期、標題、路線、三餐，以及 `items`（景點 `spot`／住宿 `stay`／美食 `food`）。每個 item 有 `leg`（前一站來的移動方式與時間）、`drive`（彈窗裡的交通預估）、`photo`（拍照角度）、`blog`（推薦重點）、`q`（Google Maps 查詢字）。**每日行程分頁只顯示 spot 和 stay**；`DAYS` 裡的 food 是舊資料，已經不顯示。 |
| `PHOTO` | 景點照片對照表：依景點名稱覆蓋 `img`、`cap`（照片實際拍的地點）、`credit`（作者／授權）。`img` 是 Unsplash ID，或 `wm:<Wikimedia 檔名>`。 |
| `OFFICIAL` | 每天的「官方行程內容」（旅行社原文摘要）。自由行沒有旅行社行程，可改成「當日重點」或拿掉。 |
| `FOOD` | 美食特搜清單（只放自理餐）：`d` 天數、`area`、`tag` 必吃重點、`from` 怎麼去、`info` 地址／營業時間、`warn` 衝突提醒、`tips`、`photo`、`q`、`alt`（第二家店）、`ig`／`igLink`、`th`。 |
| `TB`／`ALT_TB` | 店名 → Tabelog 店家頁路徑（接在 `https://tabelog.com/` 後面）。 |
| `GROUP_MEALS` | 團餐（已含）清單，顯示在美食分頁最下方。 |
| `HOTELS` | 實用資訊分頁的飯店清單（地址、電話、導航）。 |
| `AREA_ORDER` | 美食分頁每天的區域標題，目前寫死。 |

已知可以改進的地方：資料和版面寫在同一個檔案；`DAYS` 裡留有不用的 food item；`AREA_ORDER` 寫死。新旅行可以考慮把資料抽成 `trip.json`，版面共用。

---

## hongkong-2026（香港美食地圖）

從 `foodieYu/2026hk-food-map` 原樣搬過來的，類型和九州不同：資料從 Yu 的 Google 試算表讀取，`apps-script/Code.gs` 是試算表端的程式。只用相對路徑。改它之前先問 Yu，不要順手重構。

---

## seoul-2027（地圖＋選店，自由行可沿用的版型）

- Yu 指定：香港版的地圖，加上九州版的清單。只固定每天的區域，每餐留 2–3 個選項。
- 每次改 `trip.js`，要把 `index.html` 裡 `trip.js?v=` 的版本號一起改，不然瀏覽器會用舊資料。
- 資料全在 `trip.js`：`shops`（店家、座標、時間、評語、照片授權）和 `days`（每天的步驟，`opts` 是該時段可選的店）。改行程只改這個檔案。
- 座標與時間來自 Kakao 地圖；韓國導航連 Kakao／NAVER，不連 Google。
- 每家店由同行的人各自勾「誰想吃」。`trip.js` 的 `sheet` 填入旅程的試算表 ID，就會和香港版共用後台同步（欄位「想吃的人」，名字讀「設定」分頁的「同行的人」）；沒填時存在各自的瀏覽器，用分享連結 `?n=&w=` 合併。
- 店名有 ※ 是自己翻的中文，不是官方名稱。

---

## 工作流程

1. 先讀這份檔案，再讀該次旅行的「定案行程」。
2. 新網站：先提出 2–3 個改版方向給 Yu 挑。
3. 做完用 Playwright 以手機尺寸（例：iPhone 13）測試：三個分頁和每一天都切換過、彈窗打得開、沒有 JS 錯誤、`scrollWidth` 等於視窗寬度。
4. 推上 `main` 後，用瀏覽器打開正式網址，確認照片都載入得出來，而且和地點相符。
5. 回報時說明改了什麼，以及哪些資料查不到、需要 Yu 確認。

### seoul-2027 的店家實拍
- 網站是公開的，不要把別人的照片存進 repo。店家實拍用 Threads／IG 官方嵌入：`trip.js` 店家的 `post`（貼文網址，不含 `/embed`）和 `pn`（分店不同時的說明）。
- 放之前要打開嵌入頁看過，確認內容真的是那家店。
