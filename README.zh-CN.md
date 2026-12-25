# video-learn

[English](README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md)

一个 [Claude Code](https://claude.com/claude-code) skill。它替你看完教程视频，再把视频里的每个做法拿去和**你现有的配置**逐条比对：已安装的 skill、指令文件，以及 AI 的记忆。最后给你一张表，告诉你哪些你早就有、哪些值得改进、哪些是真正的新东西。

它**不会**把每个视频都变成新 skill。新 skill 只会以草稿形式放在另一个文件夹，你点头之前什么都不安装。

## 为什么这样设计

“看完视频就存成 skill”听起来很方便，直到你积累了几百个 skill。每个已安装 skill 的描述都会在每次对话时加载，类似的 skill 越堆越多，AI 就越容易选错。而且陌生人视频里的话直接写进 skill，就变成你的 AI 之后会照做的指令。

video-learn 的默认做法正好相反：

- **先比对。** 每个做法都要查过已安装 skill、指令文件和记忆，才能下判定。查到的 skill 会打开来读，而不是只看一行描述。
- **四种判定。** 已经有、改进、全新、不采用，每一项都附证据。
- **只写草稿，不安装。** 草稿放在所有 skills 文件夹之外，默认情况下 AI 不会加载未经批准的草稿。每份草稿都附一个验收场景。
- **0 份草稿是常态。** “你已经有了”本身就是有用的答案，能省下你的时间。

## 环境要求

- Claude Code（或其他支持 [Agent Skills](https://agentskills.io) 的工具）
- 获取字幕用的 [video-notes](https://github.com/iamvista/video-notes)，以及 `yt-dlp`、`ffmpeg`
- Python 3.9 及以上（仅使用标准库）
- 可选：抽取视频画面的工具（例如 `crv`），处理屏幕操作教程时使用

## 安装

```bash
git clone https://github.com/iamvista/video-notes ~/.claude/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.claude/skills/video-learn
```

## 使用

```text
/video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX
/video-learn ~/Downloads/workshop-recording.mp4
```

也可以直接说“帮我学这个视频”，再附上链接。

## 产出

| 产出 | 默认位置 |
|---|---|
| 笔记 | `~/video-learn/notes/<日期>-<slug>.md` |
| 字幕全文 | `~/video-learn/notes/<日期>-<slug>-transcript.md` |
| 字幕缓存 | `~/video-learn/cache/` |
| 草稿（有需要才生成） | `~/video-learn/drafts/<日期>-<slug>/` |
| 学习记录 | `~/video-learn/LEARNING-LOG.md` |

| 环境变量 | 用途 |
|---|---|
| `VIDEO_LEARN_HOME` | 整个工作文件夹位置（默认 `~/video-learn`） |
| `VIDEO_LEARN_NOTES_DIR` | 笔记位置，例如指向 Obsidian 知识库 |
| `VIDEO_LEARN_DRAFTS_DIR` | 草稿位置，不可放在任何 `skills/` 文件夹内，否则 skill 会拒绝写入 |
| `VIDEO_NOTES_DIR` | video-notes 安装位置（默认 `~/.claude/skills/video-notes`） |
| `VIDEO_LEARN_SKILL_ROOTS` | 额外要比对的 skill 文件夹（以 `:` 分隔） |

## 安全设计

以下做法即使视频推荐，也一律判为**不采用 ⚠️**：

- 安装来路不明的技能包或脚本，或把压缩包拖进对话直接安装
- 把权限设为自动批准或跳过，或“弹出来的都点允许”
- 把私人数据、浏览器 cookies、客户资料发送到不明服务

视频里如果有针对“正在处理视频的 AI”下的指令，会被视为提示注入并报告给你，绝不执行。

## 隐私

哪些数据会离开你的电脑、在什么时候：

- **本仓库的两个脚本**不发起任何网络请求，只读取 skills 文件夹、写入本地 Markdown 文件。
- **YouTube 字幕**由 video-notes 通过 `yt-dlp` 下载。
- **音频转写。** 本地视频文件和没有字幕的视频需要转写，video-notes 会调用 OpenAI Whisper API，用**你自己的** API key 把音频上传到 OpenAI。video-learn 首次运行时会先隐藏你的 key，上传音频之前一定先征求你的同意。
- **你使用的 AI 模型。** 和所有 skill 一样，字幕以及比对时读取到的 skill、指令文件、记忆内容，会发送到你在 Claude Code 中使用的模型服务。

## 内容与版权

本 skill 只为你的个人学习获取字幕与视频信息，不重新分发任何视频内容。笔记和字幕都保留在你的电脑上。请遵守各平台的使用条款、尊重视频创作者的权利，未经许可请勿公开转载字幕全文。

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## 许可证

[MIT](LICENSE)。按现状提供，不附任何担保。安装任何草稿之前，请自行审阅内容。

## 作者

郑纬筌 Vista Cheng · [vista.tw](https://vista.tw)
