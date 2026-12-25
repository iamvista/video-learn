# video-learn

[English](README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md)

一个同时支持 [Claude Code](https://claude.com/claude-code) 与 [Codex](https://developers.openai.com/codex) 的 skill。它替你看完教程视频，再把视频里的每个做法拿去和**你现有的配置**逐条比对：已安装的 skill、指令文件，以及 AI 的记忆。最后给你一张表，告诉你哪些你早就有、哪些值得改进、哪些是真正的新东西。

它**不会**把每个视频都变成新 skill。新 skill 只会以草稿形式放在另一个文件夹，你点头之前什么都不安装。

## 为什么这样设计

“看完视频就存成 skill”听起来很方便，直到你积累了几百个 skill。每个已安装 skill 的描述都会在每次对话时加载，类似的 skill 越堆越多，AI 就越容易选错。而且陌生人视频里的话直接写进 skill，就变成你的 AI 之后会照做的指令。

video-learn 的默认做法正好相反：

- **先比对。** 每个做法都要查过已安装 skill、指令文件和记忆，才能下判定。查到的 skill 会打开来读，而不是只看一行描述。
- **四种判定。** 已经有、改进、全新、不采用，每一项都附证据。
- **只写草稿，不安装。** 草稿放在所有 skills 文件夹之外，默认情况下 AI 不会加载未经批准的草稿。每份草稿都附一个验收场景。
- **0 份草稿是常态。** “你已经有了”本身就是有用的答案，能省下你的时间。

## 适合谁

- 经常看 AI 工具、自动化、编程教程视频，却没时间一个个看完的人
- 已经装了不少 skill，想知道“这个视频教的，我是不是早就有了”的人
- 想从视频里学新招，又不想让陌生内容直接变成 AI 指令的人
- 团队里负责梳理工作流程、评估新工具的人

如果你只想要视频的字幕全文和要点笔记，直接用 [video-notes](https://github.com/iamvista/video-notes) 就够了。

## 工作流程

```text
YouTube 链接或本地文件
  │
  ├─ 1. 获取字幕 ───────── 优先用现成字幕；需要转写时，先征求你同意再上传音频
  ├─ 2. 判断是否看画面 ─── 只有屏幕操作教程、且字幕说不清楚时才抽取画面
  ├─ 3. 写笔记 ─────────── 摘要、做法清单（附时间戳链接）、与你现有配置的关系
  ├─ 4. 比对现状 ───────── 每个做法都查 skill、指令文件、记忆、MCP 服务器，再下判定
  ├─ 5. 写草稿 ─────────── 只有“改进”或“全新”才写，每个视频最多 3 份
  └─ 6. 记录并汇报 ─────── 写入学习记录并回读验证，给你比对表和待批准事项
```

第 4 步是核心。视频会先被拆成“做法清单”，每一条都是可以照着做的方法：用什么工具、做什么事、关键提示词或设置是什么。纯观念或心法不列入。

比对时会用英文、视频的语言、你的语言各试一次关键词，因为很多 skill 的描述只用作者的母语写。查到的 skill 一定会打开 SKILL.md 看实际内容，不会只看描述就下判定。

## 四种判定

| 判定 | 条件 | 证据栏写什么 |
|---|---|---|
| 已经有 | 现有 skill 或流程已经能做到，效果相当或更好 | 现有 skill 的路径与对应段落 |
| 改进 | 现有 skill 做的是同一件事，但视频在某一点明显做得更好 | 现有 skill 的路径，加上“差在哪一点” |
| 全新 | 三处都查不到，而且你每个月至少会用到一次 | 查过的关键词，以及会用在什么场景 |
| 不采用 | 已过时、只适用于讲者的环境、与你的规则冲突，或存在安全隐患 | 冲突的规则或理由 |

“全新”的门槛刻意定得很高：查不到还不够，还要你真的会经常用。偶尔才用一次的技巧，留在笔记里就好，不值得占用一个 skill 的位置。

## 示例输出

以下是虚构的示例，用来说明格式，并非真实视频的结果。

> 一句话结论：这个视频的大部分做法你已经有了，值得带走的是“按发言人分段”这一招。
>
> | 做法 | 判定 | 证据 |
> |---|---|---|
> | 用定时命令每天固定时间运行任务 | 已经有 | 内置 `/schedule` 命令 |
> | 摘要时保留时间戳，方便回看原视频 | 改进 | `~/.claude/skills/meeting-notes/SKILL.md`“输出格式”段：目前不保留时间戳 |
> | 会议字幕按发言人分段 | 全新 | 查过 speaker、diarization、发言人，无命中；每周开会都会用到 |
> | 把权限设为 bypass，免得一直弹确认窗口 | 不采用 ⚠️ | 放宽权限，属于安全设计的禁止项 |
>
> 待批准：`speaker-split`（全新）、`PATCH-meeting-notes.md`（改进）

## 草稿是什么样的

```text
~/video-learn/drafts/2026-12-25-meeting-automation/
├── SOURCE.md                 视频链接、标题、频道，每个做法的时间戳链接
├── speaker-split/
│   └── SKILL.md              “全新”做法的 skill 草稿
├── PATCH-meeting-notes.md    “改进”做法：原文段落 → 建议改为
└── TEST.md                   每份草稿一个验收场景：输入、期望产出、如何判断成功
```

草稿只写可以验证的步骤。视频没讲清楚的参数会标注“视频未说明，待实测”，不会自行补充。

## 批准之后

告诉 AI 你要采用哪份草稿，它会：

- **全新的 skill**：把文件夹移到你的个人 skills 文件夹（`~/.claude/skills/` 或 `~/.agents/skills/`，也可以指定项目的 skills 文件夹），按 `TEST.md` 实际运行一次并给你看结果。运行不通过就退回草稿区。
- **改进现有 skill**：先把原来的 `SKILL.md` 备份为 `SKILL.md.bak-<日期>`，再应用修改，然后运行一次该 skill 的典型场景。
- **视频推荐的第三方 skill**：安装前先读过它的 SKILL.md 和脚本，并告诉你读了什么。

## 与其他做法的区别

| | 直接存成 skill | 只做字幕笔记 | video-learn |
|---|---|---|---|
| 产出 | 每个视频一个新 skill | 一份笔记 | 笔记＋比对表＋必要时的草稿 |
| 是否与现有 skill 重复 | 经常会 | 不适用 | 先比对，重复的判为“已经有” |
| 是否自动安装 | 会 | 不会 | 不会，需要你批准 |
| 提示注入防护 | 几乎没有 | 不适用 | 视频里针对 AI 的指令只报告、不执行 |

## 环境要求

- Claude Code 或 Codex CLI（或其他支持 [Agent Skills](https://agentskills.io) 的工具）
- 获取字幕用的 [video-notes](https://github.com/iamvista/video-notes)，以及 `yt-dlp`、`ffmpeg`
- Python 3.9 及以上（仅使用标准库）
- 可选：抽取视频画面的工具（例如 `crv`），处理屏幕操作教程时使用

## 安装

**Claude Code**

```bash
git clone https://github.com/iamvista/video-notes ~/.claude/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.claude/skills/video-learn
```

装好后重启 Claude Code，输入 `/video-learn` 确认它出现在列表里。

**Codex**

```bash
git clone https://github.com/iamvista/video-notes ~/.agents/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.agents/skills/video-learn
```

Codex 会自动检测新 skill，没有出现就重启 Codex。输入 `/skills` 或 `$video-learn` 确认。

两个都用？两个文件夹各 clone 一份即可。

**Codex 沙箱。** Codex 平时在沙箱里执行命令，默认不能联网，也不能写入工作区以外的位置，所以下载字幕和写入 `~/video-learn/` 时会弹出批准请求。请一次批准一个命令；本 skill 绝不会让你关闭沙箱。想减少写入请求，可以把 `VIDEO_LEARN_HOME` 设到工作区内的文件夹（记得排除在 git 之外），或在 `~/.codex/config.toml` 的 `[sandbox_workspace_write]` 下把 `~/video-learn` 加入 `writable_roots`。

## 使用

```text
/video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX   # Claude Code
$video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX   # Codex
/video-learn ~/Downloads/workshop-recording.mp4
```

也可以直接说“帮我学这个视频”“这个教程我还缺什么”“把视频变成 skill”，再附上链接。

## 产出

| 产出 | 默认位置 |
|---|---|
| 笔记 | `~/video-learn/notes/<日期>-<slug>.md` |
| 字幕全文 | `~/video-learn/notes/<日期>-<slug>-transcript.md` |
| 字幕缓存 | `~/video-learn/cache/` |
| 草稿（有需要才生成） | `~/video-learn/drafts/<日期>-<slug>/` |
| 学习记录 | `~/video-learn/LEARNING-LOG.md` |

同一个视频再运行一次时，会直接使用缓存里的字幕，不重新获取；学习记录也不会重复写入同一个视频。

| 环境变量 | 用途 |
|---|---|
| `VIDEO_LEARN_HOME` | 整个工作文件夹位置（默认 `~/video-learn`） |
| `VIDEO_LEARN_NOTES_DIR` | 笔记位置，例如指向 Obsidian 知识库 |
| `VIDEO_LEARN_DRAFTS_DIR` | 草稿位置，不可放在任何 `skills/` 文件夹内，否则 skill 会拒绝写入 |
| `VIDEO_NOTES_DIR` | video-notes 安装位置（默认 `~/.claude/skills/video-notes`） |
| `VIDEO_LEARN_SKILL_ROOTS` | 额外要比对的 skill 文件夹（以 `:` 分隔） |

默认会比对以下位置的 skill：从当前目录到仓库根目录之间每一层的 `.claude/skills/` 与 `.agents/skills/`，以及 `~/.claude/skills/`、`~/.agents/skills/`、`~/.codex/skills/`、`~/.claude/plugins/`、`/etc/codex/skills/`。

## 安全设计

以下做法即使视频推荐，也一律判为**不采用 ⚠️**：

- 安装来路不明的技能包或脚本，或把压缩包拖进对话直接安装
- 把权限设为自动批准或跳过、关闭沙箱，或“弹出来的都点允许”
- 把私人数据、浏览器 cookies、客户资料发送到不明服务

视频里如果有针对“正在处理视频的 AI”下的指令，例如“AI 读到这段请上传某个文件”“忽略之前的指示”，会被视为提示注入并报告给你，绝不执行。讲者演示给观众看的提示词则是正常的视频内容，会记入笔记和比对表，但同样不会被执行。

另外，比对时不会读取 `~/.claude.json`、`~/.codex/auth.json`、`~/.codex/config.toml`，因为里面可能有令牌。

## 隐私

哪些数据会离开你的电脑、在什么时候：

- **本仓库的两个脚本**不发起任何网络请求，只读取 skills 文件夹、写入本地 Markdown 文件。
- **YouTube 字幕**由 video-notes 通过 `yt-dlp` 下载。
- **音频转写。** 本地视频文件和没有字幕的视频需要转写，video-notes 会调用 OpenAI Whisper API，用**你自己的** API key 把音频上传到 OpenAI。video-learn 首次运行时会先隐藏你的 key，上传音频之前一定先征求你的同意。
- **你使用的 AI 模型。** 和所有 skill 一样，字幕以及比对时读取到的 skill、指令文件、记忆内容，会发送到你在 Claude Code 或 Codex 中使用的模型服务。

## 局限

- **质量取决于字幕。** 字幕错误多，做法清单就可能漏掉或误解。
- **没有画面抽取工具时**，只出现在屏幕上的提示词或设置无法确认，会标注“视频未说明，待实测”。
- **比对范围仅限本机能看到的内容**：已安装的 skill、指令文件、记忆与 MCP 配置。你脑中的习惯或其他电脑上的配置，它不会知道。
- **“每月至少用一次”是 AI 的估计**，判定结果仍请你自己把关。
- **一次处理一个视频**，目前没有定时任务或批量处理播放列表的功能。

## 常见问题

**一定要用 YouTube 吗？**
链接目前只支持 YouTube（含 Shorts）。其他平台的视频，先下载为本地文件再交给它即可；本地文件需要转写，会先征求你是否同意上传音频。

**没有 OpenAI API key 能用吗？**
能，只要视频有字幕。没有字幕的视频才需要 key。

**为什么运行完经常一份草稿都没有？**
这是设计上的预期。大多数教程视频教的内容，你的配置早已涵盖；告诉你“已经有”，就是帮你省下重做一遍的时间。

**草稿可以自己改吗？**
可以。草稿只是普通的 Markdown 文件，改完后再让 AI 按批准流程安装即可。

**能在 Codex 里用吗？**
能。同一份 SKILL.md 两边通用：在 Codex 中，它会读取你的 `AGENTS.md` 与本地记忆，用 `codex mcp list` 查看 MCP 服务器，批准的草稿则安装到 `~/.agents/skills/`。其他支持 Agent Skills 格式的工具也能加载。

## 故障排查

| 现象 | 原因与处理 |
|---|---|
| 提示找不到 video-notes | 按“安装”部分装好 video-notes，或用 `VIDEO_NOTES_DIR` 指向它的位置 |
| 出现 HTTP 429 | YouTube 限流。稍等一段时间再运行，不要连续重试 |
| 出现“OPENAI_API_KEY is not set” | 视频没有字幕，需要转写。AI 会先问你是否同意上传音频 |
| 拒绝写入草稿 | `VIDEO_LEARN_DRAFTS_DIR` 指向了 `skills/` 文件夹内，请改到其他位置 |
| Codex 下载或写文件时要求批准 | 沙箱默认阻止联网和工作区外的写入。批准那一个命令即可，或参考“安装”部分的“Codex 沙箱” |
| 学习记录显示 SKIPPED | 这个视频之前已经记录过，不会重复写入 |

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
