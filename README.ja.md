# video-learn

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語**

[Claude Code](https://claude.com/claude-code) 用の skill です。チュートリアル動画をあなたの代わりに見て、動画で紹介された手法を一つずつ、**あなたの今の環境**と照らし合わせます。照合先は、インストール済みの skill、指示ファイル、エージェントのメモリです。結果は一枚の表にまとまり、すでに持っているもの、改善する価値があるもの、本当に新しいものがひと目でわかります。

すべての動画を新しい skill に変えることは**しません**。新しい skill は別フォルダの下書きとしてだけ作られ、あなたが承認するまで何もインストールされません。

## なぜこの設計なのか

「動画を見たら skill として保存」は便利に聞こえますが、skill が数百個に増えると話が変わります。インストール済み skill の説明文は毎回のセッションで読み込まれるため、似た skill が増えるほどエージェントは選び間違えやすくなります。さらに、見知らぬ人の動画の言葉をそのまま skill に書き込めば、それはあとでエージェントが従う指示になってしまいます。

video-learn はその逆を既定にしています。

- **まず照合。** 各手法は、インストール済み skill、指示ファイル、メモリを確認してから判定します。ヒットした skill は一行の説明文だけで判断せず、中身を開いて読みます。
- **四つの判定。** 既にある／改善／新規／不採用。どれにも根拠を添えます。
- **インストールせず、下書きだけ。** 下書きはすべての skills フォルダの外に置くため、未承認の下書きが既定で読み込まれることはありません。下書きごとに受け入れテストが付きます。
- **下書きゼロが普通。** 「もう持っています」も役に立つ答えです。あなたの時間を節約します。

## 必要なもの

- Claude Code（または [Agent Skills](https://agentskills.io) に対応した他のツール）
- 字幕取得用の [video-notes](https://github.com/iamvista/video-notes)、および `yt-dlp` と `ffmpeg`
- Python 3.9 以上（標準ライブラリのみ）
- 任意：画面操作のチュートリアル向けに、`crv` などのフレーム抽出ツール

## インストール

```bash
git clone https://github.com/iamvista/video-notes ~/.claude/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.claude/skills/video-learn
```

## 使い方

```text
/video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX
/video-learn ~/Downloads/workshop-recording.mp4
```

リンクを添えて「この動画を学んで」と頼むだけでも動きます。

## 出力

| 出力 | 既定の場所 |
|---|---|
| ノート | `~/video-learn/notes/<日付>-<slug>.md` |
| 文字起こし | `~/video-learn/notes/<日付>-<slug>-transcript.md` |
| 文字起こしキャッシュ | `~/video-learn/cache/` |
| 下書き（必要な場合のみ） | `~/video-learn/drafts/<日付>-<slug>/` |
| 学習ログ | `~/video-learn/LEARNING-LOG.md` |

| 環境変数 | 用途 |
|---|---|
| `VIDEO_LEARN_HOME` | 作業フォルダ全体（既定 `~/video-learn`） |
| `VIDEO_LEARN_NOTES_DIR` | ノートの保存先。Obsidian の保管庫内なども指定可能 |
| `VIDEO_LEARN_DRAFTS_DIR` | 下書きの保存先。`skills/` フォルダの中は不可で、指定すると skill が書き込みを拒否します |
| `VIDEO_NOTES_DIR` | video-notes のインストール先（既定 `~/.claude/skills/video-notes`） |
| `VIDEO_LEARN_SKILL_ROOTS` | 追加で照合する skill フォルダ（`:` 区切り） |

## 安全性

次のものは、動画が勧めていても常に**不採用 ⚠️** と判定します。

- 出所不明の skill パックやスクリプトのインストール、アーカイブをチャットにドラッグしてそのままインストールすること
- 権限を自動承認やバイパスに設定すること、「出てきたものは全部許可」
- 個人データ、ブラウザの cookie、顧客の資料を不明なサービスに送ること

動画の中に、処理している AI に向けた文があれば、プロンプトインジェクションとして扱い、報告するだけで実行はしません。

## プライバシー

どのデータが、いつ、あなたのマシンの外に出るか：

- **このリポジトリの二つのスクリプト**はネットワーク通信を一切行いません。skills フォルダを読み、ローカルの Markdown ファイルを書くだけです。
- **YouTube の字幕**は video-notes が `yt-dlp` でダウンロードします。
- **音声の文字起こし。** ローカルの動画ファイルや字幕のない動画は文字起こしが必要です。video-notes は OpenAI Whisper API を使い、**あなた自身の** API キーで音声を OpenAI にアップロードします。video-learn は初回実行時にキーを隠し、音声をアップロードする前に必ず確認を求めます。
- **使用している AI モデル。** 他の skill と同じく、文字起こしと、照合中に読み込んだ skill、指示ファイル、メモリの内容は、Claude Code で使っているモデルの提供元に送信されます。

## コンテンツと著作権

この skill は、あなた個人の学習のために字幕と動画情報を取得するだけで、動画コンテンツを再配布することはありません。ノートと文字起こしはあなたのマシンに残ります。各プラットフォームの利用規約と動画制作者の権利を尊重し、許可なく文字起こしを公開しないでください。

## テスト

```bash
python3 -m unittest discover -s tests -v
```

## ライセンス

[MIT](LICENSE)。現状のまま提供され、いかなる保証もありません。下書きをインストールする前に、内容をご自身で確認してください。

## 作者

鄭緯筌 Vista Cheng · [vista.tw](https://vista.tw)
