# video-learn

[English](README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

一個 [Claude Code](https://claude.com/claude-code) skill。它替你看完教學影片，再把影片裡每個做法拿去和**你現有的設定**逐條比對：已安裝的 skill、指令檔，以及 AI 的記憶。最後給你一張表，告訴你哪些你早就有、哪些值得補強、哪些是真的新東西。

它**不會**把每支影片都變成新 skill。新 skill 只會以草稿形式放在另一個資料夾，你點頭之前什麼都不安裝。

## 為什麼這樣設計

「看完影片就存成 skill」聽起來很方便，直到你累積了幾百個 skill。每個已安裝 skill 的描述都會在每次對話時載入，類似的 skill 越堆越多，AI 就越容易選錯。而且陌生人影片裡的話直接寫進 skill，就變成你的 AI 之後會照做的指令。

video-learn 的預設做法正好相反：

- **先比對。** 每個做法都要查過已安裝 skill、指令檔和記憶，才能下判定。查到的 skill 會打開來讀，不是只看一行描述。
- **四種判定。** 已經有、補強、全新、不採用，每一項都附證據。
- **只寫草稿，不安裝。** 草稿放在所有 skills 資料夾之外，預設情況下 AI 不會載入沒核准的草稿。每份草稿都附一個驗收情境。
- **0 份草稿是常態。** 「你已經有了」本身就是有用的答案，省下你的時間。

## 環境需求

- Claude Code（或其他支援 [Agent Skills](https://agentskills.io) 的工具）
- 抓逐字稿用的 [video-notes](https://github.com/iamvista/video-notes)，以及 `yt-dlp`、`ffmpeg`
- Python 3.9 以上（只用標準函式庫）
- 選用：抽影片畫面的工具（例如 `crv`），處理螢幕操作教學時用

## 安裝

```bash
git clone https://github.com/iamvista/video-notes ~/.claude/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.claude/skills/video-learn
```

## 使用

```text
/video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX
/video-learn ~/Downloads/workshop-recording.mp4
```

也可以直接說「幫我學這支影片」，再附上網址。

## 產出

| 產出 | 預設位置 |
|---|---|
| 筆記 | `~/video-learn/notes/<日期>-<slug>.md` |
| 逐字稿 | `~/video-learn/notes/<日期>-<slug>-transcript.md` |
| 逐字稿快取 | `~/video-learn/cache/` |
| 草稿（有需要才產生） | `~/video-learn/drafts/<日期>-<slug>/` |
| 學習紀錄 | `~/video-learn/LEARNING-LOG.md` |

| 環境變數 | 用途 |
|---|---|
| `VIDEO_LEARN_HOME` | 整個資料夾位置（預設 `~/video-learn`） |
| `VIDEO_LEARN_NOTES_DIR` | 筆記位置，例如指到 Obsidian 知識庫 |
| `VIDEO_LEARN_DRAFTS_DIR` | 草稿位置，不可放在任何 `skills/` 資料夾內，否則 skill 會拒絕寫入 |
| `VIDEO_NOTES_DIR` | video-notes 安裝位置（預設 `~/.claude/skills/video-notes`） |
| `VIDEO_LEARN_SKILL_ROOTS` | 額外要比對的 skill 資料夾（以 `:` 分隔） |

## 安全設計

以下做法就算影片推薦，也一律判為**不採用 ⚠️**：

- 安裝來路不明的技能包或腳本，或把壓縮檔拖進對話直接安裝
- 把權限設成自動核准或略過，或「跳出來的都按允許」
- 把私人資料、瀏覽器 cookies、客戶資料送到不明服務

影片裡若有針對「正在處理影片的 AI」下的指令，會被視為提示注入並回報給你，絕不執行。

## 隱私

哪些資料會離開你的電腦、什麼時候：

- **這個 repo 的兩支腳本**不發出任何網路連線，只讀取 skills 資料夾、寫入本機 Markdown 檔。
- **YouTube 字幕**由 video-notes 透過 `yt-dlp` 下載。
- **音訊轉錄。** 本機影片檔和沒有字幕的影片需要轉錄，video-notes 會用 OpenAI Whisper API，音訊會用**你自己的** API key 上傳到 OpenAI。video-learn 第一次執行時會先隱藏你的 key，要上傳音訊之前一定先問你。
- **你使用的 AI 模型。** 和所有 skill 一樣，逐字稿以及比對時讀到的 skill、指令檔、記憶內容，會送到你在 Claude Code 使用的模型服務。

## 內容與著作權

這個 skill 只為你個人學習抓取字幕與影片資訊，不重新散布任何影片內容。筆記和逐字稿都留在你的電腦上。請遵守各平臺的使用條款、尊重影片創作者的權利，未經同意請勿公開轉貼逐字稿。

## 測試

```bash
python3 -m unittest discover -s tests -v
```

## 授權

[MIT](LICENSE)。依現狀提供，不附任何擔保。安裝任何草稿之前，請自行審閱內容。

## 作者

鄭緯筌 Vista Cheng · [vista.tw](https://vista.tw)
