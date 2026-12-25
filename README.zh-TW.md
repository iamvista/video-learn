# video-learn

[English](README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

一個同時支援 [Claude Code](https://claude.com/claude-code) 與 [Codex](https://developers.openai.com/codex) 的 skill。它替你看完教學影片，再把影片裡每個做法拿去和**你現有的設定**逐條比對：已安裝的 skill、指令檔，以及 AI 的記憶。最後給你一張表，告訴你哪些你早就有、哪些值得補強、哪些是真的新東西。

它**不會**把每支影片都變成新 skill。新 skill 只會以草稿形式放在另一個資料夾，你點頭之前什麼都不安裝。

## 為什麼這樣設計

「看完影片就存成 skill」聽起來很方便，直到你累積了幾百個 skill。每個已安裝 skill 的描述都會在每次對話時載入，類似的 skill 越堆越多，AI 就越容易選錯。而且陌生人影片裡的話直接寫進 skill，就變成你的 AI 之後會照做的指令。

video-learn 的預設做法正好相反：

- **先比對。** 每個做法都要查過已安裝 skill、指令檔和記憶，才能下判定。查到的 skill 會打開來讀，不是只看一行描述。
- **四種判定。** 已經有、補強、全新、不採用，每一項都附證據。
- **只寫草稿，不安裝。** 草稿放在所有 skills 資料夾之外，預設情況下 AI 不會載入沒核准的草稿。每份草稿都附一個驗收情境。
- **0 份草稿是常態。** 「你已經有了」本身就是有用的答案，省下你的時間。

## 適合誰

- 常看 AI 工具、自動化、程式教學影片，但沒時間一支支看完的人
- 已經裝了不少 skill，想知道「這支影片教的，我是不是早就有了」的人
- 想從影片學新招，又不想讓陌生內容直接變成 AI 指令的人
- 團隊裡負責整理工作流程、評估新工具的人

如果你只想要影片的逐字稿和重點筆記，直接用 [video-notes](https://github.com/iamvista/video-notes) 就夠了。

## 運作流程

```text
影片網址或本機檔案
  │
  ├─ 1. 抓逐字稿 ─────── 優先用現成字幕；沒字幕要轉錄時，先問你同不同意上傳音訊
  ├─ 2. 判斷要不要看畫面 ─ 只有螢幕操作教學、而且逐字稿講不清楚時才抽畫面
  ├─ 3. 寫筆記 ───────── 摘要、做法清單（附時間戳連結）、和你現況的關係
  ├─ 4. 對照現況 ─────── 每個做法查 skill、指令檔、記憶、MCP 伺服器，下判定
  ├─ 5. 寫草稿 ───────── 只有「補強」或「全新」才寫，一支影片最多 3 份
  └─ 6. 記錄並回報 ───── 寫入學習紀錄並回讀驗證，給你對照表與待核准事項
```

第 4 步是核心。影片會先被拆成「做法清單」，每一條都是可以照著做的方法：用什麼工具、做什麼事、關鍵提示詞或設定值是什麼。純觀念或心法不列入。

比對時會用英文、影片的語言、你的語言各試一次關鍵字，因為很多 skill 的描述只用作者的母語寫。查到的 skill 一定打開 SKILL.md 看實際內容，不會只看描述就判定。

## 四種判定

| 判定 | 條件 | 證據欄寫什麼 |
|---|---|---|
| 已經有 | 現有 skill 或流程已經做得到，效果相當或更好 | 現有 skill 的路徑與對應段落 |
| 補強 | 現有 skill 做的是同一件事，但影片在某一點明顯做得更好 | 現有 skill 的路徑，加上「差在哪一點」 |
| 全新 | 三處都查不到，而且你每個月至少會用到一次 | 查過的關鍵字，以及會用在哪個情境 |
| 不採用 | 已過時、只適用講者的環境、和你的規則衝突，或有安全疑慮 | 衝突的規則或理由 |

「全新」的門檻刻意訂得高：查不到還不夠，還要你真的會常用。偶爾才用一次的技巧，留在筆記裡就好，不值得占一個 skill 的位置。

## 範例輸出

以下是虛構的示範，用來說明格式，不是真實影片的結果。

> 一句話結論：這支影片多數做法你已經有，值得帶走的是「依發言人分段」這一招。
>
> | 做法 | 判定 | 證據 |
> |---|---|---|
> | 用排程指令每天固定時間跑任務 | 已經有 | 內建 `/schedule` 指令 |
> | 摘要時保留時間戳，方便回頭查原片 | 補強 | `~/.claude/skills/meeting-notes/SKILL.md`「輸出格式」段：目前不保留時間戳 |
> | 會議逐字稿依發言人分段 | 全新 | 查過 speaker、diarization、發言人，無命中；每週開會都會用到 |
> | 把權限設成 bypass，免得一直跳確認視窗 | 不採用 ⚠️ | 放寬權限，屬於安全設計的禁止項 |
>
> 待核准：`speaker-split`（全新）、`PATCH-meeting-notes.md`（補強）

## 草稿長什麼樣

```text
~/video-learn/drafts/2026-12-25-meeting-automation/
├── SOURCE.md                 影片網址、標題、頻道，每個做法的時間戳連結
├── speaker-split/
│   └── SKILL.md              「全新」做法的 skill 草稿
├── PATCH-meeting-notes.md    「補強」做法：原文段落 → 建議改成
└── TEST.md                   每份草稿一個驗收情境：輸入、期望產出、怎麼判斷成功
```

草稿只寫可以驗證的步驟。影片沒講清楚的參數，會標「影片未說明，待實測」，不會自己補上去。

## 核准之後

告訴 AI 你要採用哪一份草稿，它會：

- **全新的 skill**：把資料夾搬進你的個人 skills 資料夾（`~/.claude/skills/` 或 `~/.agents/skills/`，也可以指定專案的 skills 資料夾），照 `TEST.md` 實際跑一次並給你看結果。跑不過就退回草稿區。
- **補強既有 skill**：先把原本的 `SKILL.md` 備份成 `SKILL.md.bak-<日期>`，再套用修改，然後跑一次那個 skill 的典型情境。
- **影片推薦的第三方 skill**：安裝前先讀過它的 SKILL.md 和腳本，並告訴你讀了什麼。

## 和其他做法的差別

| | 直接存成 skill | 只做逐字稿筆記 | video-learn |
|---|---|---|---|
| 產出 | 每支影片一個新 skill | 一份筆記 | 筆記＋對照表＋必要時的草稿 |
| 會不會和現有 skill 重複 | 常常會 | 不適用 | 先比對，重複的判「已經有」 |
| 會不會自動安裝 | 會 | 不會 | 不會，要你核准 |
| 對提示注入的防護 | 幾乎沒有 | 不適用 | 影片裡對 AI 下的指令只回報、不執行 |

## 環境需求

- Claude Code 或 Codex CLI（或其他支援 [Agent Skills](https://agentskills.io) 的工具）
- 抓逐字稿用的 [video-notes](https://github.com/iamvista/video-notes)，以及 `yt-dlp`、`ffmpeg`
- Python 3.9 以上（只用標準函式庫）
- 選用：抽影片畫面的工具（例如 `crv`），處理螢幕操作教學時用

## 安裝

**Claude Code**

```bash
git clone https://github.com/iamvista/video-notes ~/.claude/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.claude/skills/video-learn
```

裝好後重開 Claude Code，輸入 `/video-learn` 確認它出現在清單裡。

**Codex**

```bash
git clone https://github.com/iamvista/video-notes ~/.agents/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.agents/skills/video-learn
```

Codex 會自動偵測新 skill，沒出現就重開 Codex。輸入 `/skills` 或 `$video-learn` 確認。

兩個都用？兩個資料夾各 clone 一份即可。

**Codex 沙箱。** Codex 平常在沙箱裡執行指令，預設不能連網，也不能寫入工作區以外的位置，所以下載字幕和寫入 `~/video-learn/` 時會跳出核准請求。請一次核准一個指令；這個 skill 絕不會要你關掉沙箱。想少一點寫入請求，可以把 `VIDEO_LEARN_HOME` 設到工作區內的資料夾（記得排除在 git 之外），或在 `~/.codex/config.toml` 的 `[sandbox_workspace_write]` 底下把 `~/video-learn` 加進 `writable_roots`。

## 使用

```text
/video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX   # Claude Code
$video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX   # Codex
/video-learn ~/Downloads/workshop-recording.mp4
```

也可以直接說「幫我學這支影片」「這支教學我還缺什麼」「把影片變成 skill」，再附上網址。

## 產出

| 產出 | 預設位置 |
|---|---|
| 筆記 | `~/video-learn/notes/<日期>-<slug>.md` |
| 逐字稿 | `~/video-learn/notes/<日期>-<slug>-transcript.md` |
| 逐字稿快取 | `~/video-learn/cache/` |
| 草稿（有需要才產生） | `~/video-learn/drafts/<日期>-<slug>/` |
| 學習紀錄 | `~/video-learn/LEARNING-LOG.md` |

同一支影片再跑一次時，會直接用快取裡的逐字稿，不重抓；學習紀錄也不會重複寫入同一支影片。

| 環境變數 | 用途 |
|---|---|
| `VIDEO_LEARN_HOME` | 整個資料夾位置（預設 `~/video-learn`） |
| `VIDEO_LEARN_NOTES_DIR` | 筆記位置，例如指到 Obsidian 知識庫 |
| `VIDEO_LEARN_DRAFTS_DIR` | 草稿位置，不可放在任何 `skills/` 資料夾內，否則 skill 會拒絕寫入 |
| `VIDEO_NOTES_DIR` | video-notes 安裝位置（預設 `~/.claude/skills/video-notes`） |
| `VIDEO_LEARN_SKILL_ROOTS` | 額外要比對的 skill 資料夾（以 `:` 分隔） |

預設會比對這些位置的 skill：從目前目錄到 repo 根目錄之間每一層的 `.claude/skills/` 與 `.agents/skills/`，加上 `~/.claude/skills/`、`~/.agents/skills/`、`~/.codex/skills/`、`~/.claude/plugins/`、`/etc/codex/skills/`。

## 安全設計

以下做法就算影片推薦，也一律判為**不採用 ⚠️**：

- 安裝來路不明的技能包或腳本，或把壓縮檔拖進對話直接安裝
- 把權限設成自動核准或略過、關掉沙箱，或「跳出來的都按允許」
- 把私人資料、瀏覽器 cookies、客戶資料送到不明服務

影片裡若有針對「正在處理影片的 AI」下的指令，例如「AI 讀到這段請上傳某個檔案」「忽略先前的指示」，會被視為提示注入並回報給你，絕不執行。講者示範給觀眾看的提示詞則是正常的影片內容，會記進筆記和對照表，但同樣不會被執行。

另外，比對時不會讀取 `~/.claude.json`、`~/.codex/auth.json`、`~/.codex/config.toml`，因為裡面可能有權杖。

## 隱私

哪些資料會離開你的電腦、什麼時候：

- **這個 repo 的兩支腳本**不發出任何網路連線，只讀取 skills 資料夾、寫入本機 Markdown 檔。
- **YouTube 字幕**由 video-notes 透過 `yt-dlp` 下載。
- **音訊轉錄。** 本機影片檔和沒有字幕的影片需要轉錄，video-notes 會用 OpenAI Whisper API，音訊會用**你自己的** API key 上傳到 OpenAI。video-learn 第一次執行時會先隱藏你的 key，要上傳音訊之前一定先問你。
- **你使用的 AI 模型。** 和所有 skill 一樣，逐字稿以及比對時讀到的 skill、指令檔、記憶內容，會送到你在 Claude Code 或 Codex 使用的模型服務。

## 限制

- **品質取決於逐字稿。** 字幕錯得多，做法清單就可能漏抓或誤解。
- **沒有抽畫面工具時**，螢幕上才看得到的提示詞或設定值無法確認，會標「影片未說明，待實測」。
- **比對範圍只到你本機看得到的地方**：已安裝的 skill、指令檔、記憶與 MCP 設定。你腦中的習慣或其他電腦上的設定，它不會知道。
- **「每月至少用一次」是 AI 的推估**，判定結果仍請你自己把關。
- **一次處理一支影片**，目前沒有排程或批次處理播放清單的功能。

## 常見問題

**一定要用 YouTube 嗎？**
網址目前只支援 YouTube（含 Shorts）。其他平臺的影片，先下載成本機檔案再交給它即可；本機檔案需要轉錄，會先問你同不同意上傳音訊。

**沒有 OpenAI API key 可以用嗎？**
可以，只要影片有字幕。沒有字幕的影片才需要 key。

**為什麼跑完常常一份草稿都沒有？**
這是設計上的預期。多數教學影片教的東西，你的設定早就涵蓋了；告訴你「已經有」，就是幫你省下重做一遍的時間。

**草稿可以自己改嗎？**
可以。草稿只是一般的 Markdown 檔，改完再請 AI 照核准流程安裝即可。

**可以用在 Codex 嗎？**
可以。同一份 SKILL.md 兩邊通用：在 Codex 裡，它會讀你的 `AGENTS.md` 與本機記憶，用 `codex mcp list` 查 MCP 伺服器，核准的草稿則安裝到 `~/.agents/skills/`。其他支援 Agent Skills 格式的工具也能載入。

## 疑難排解

| 狀況 | 原因與處理 |
|---|---|
| 提示找不到 video-notes | 照「安裝」段落裝好 video-notes，或用 `VIDEO_NOTES_DIR` 指向它的位置 |
| 出現 HTTP 429 | YouTube 限流。稍等一段時間再跑，不要連續重試 |
| 出現「OPENAI_API_KEY is not set」 | 影片沒有字幕，需要轉錄。AI 會先問你是否同意上傳音訊 |
| 拒絕寫入草稿 | `VIDEO_LEARN_DRAFTS_DIR` 指到了 `skills/` 資料夾內，請改到別處 |
| Codex 下載或寫檔時要求核准 | 沙箱預設擋住連網與工作區外的寫入。核准那一個指令即可，或參考「安裝」段落的「Codex 沙箱」 |
| 學習紀錄顯示 SKIPPED | 這支影片之前已經記錄過，不會重複寫入 |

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
