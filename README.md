# video-learn

**English** · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

A [Claude Code](https://claude.com/claude-code) skill that watches a tutorial video for you, then compares every technique in it against **what your setup already has**: your installed skills, your instruction files, and your agent's memory. You get a table that says what you already have, what is worth improving, and what is genuinely new.

It does **not** turn every video into a new skill. New skills only appear as drafts in a separate folder, and nothing is installed until you approve it.

## Why

"Watch a video, save it as a skill" sounds great until you have hundreds of skills. Every installed skill's description is loaded into each session, so piling up near-duplicates makes the agent pick the wrong one more often. And text from a stranger's video, written straight into a skill, becomes instructions your agent will follow later.

video-learn takes the opposite default:

- **Compare first.** Each technique is checked against installed skills, instruction files, and memory before it is judged. Hits are opened and read, not judged from a one-line description.
- **Four verdicts.** Already have / Improve / New / Skip, each with evidence.
- **Drafts, not installs.** Drafts live outside every skills folder, so by default the agent never loads an unapproved one. Each draft comes with an acceptance test.
- **Zero drafts is normal.** "You already have this" is a useful answer: it saves you the time.

## Requirements

- Claude Code (or another host that supports [Agent Skills](https://agentskills.io))
- [video-notes](https://github.com/iamvista/video-notes) for transcripts, plus `yt-dlp` and `ffmpeg`
- Python 3.9+ (standard library only)
- Optional: a frame-extraction tool such as `crv`, for screen-recording tutorials

## Install

```bash
git clone https://github.com/iamvista/video-notes ~/.claude/skills/video-notes
git clone https://github.com/iamvista/video-learn ~/.claude/skills/video-learn
```

## Use

```text
/video-learn https://www.youtube.com/watch?v=XXXXXXXXXXX
/video-learn ~/Downloads/workshop-recording.mp4
```

Or just say "learn this video for me" with a link.

## What you get

| Output | Default location |
|---|---|
| Notes | `~/video-learn/notes/<date>-<slug>.md` |
| Transcript | `~/video-learn/notes/<date>-<slug>-transcript.md` |
| Transcript cache | `~/video-learn/cache/` |
| Drafts (only if needed) | `~/video-learn/drafts/<date>-<slug>/` |
| Learning log | `~/video-learn/LEARNING-LOG.md` |

| Variable | Purpose |
|---|---|
| `VIDEO_LEARN_HOME` | Base folder (default `~/video-learn`) |
| `VIDEO_LEARN_NOTES_DIR` | Notes folder, e.g. inside an Obsidian vault |
| `VIDEO_LEARN_DRAFTS_DIR` | Drafts folder. Keep it outside any `skills/` folder; the skill refuses otherwise |
| `VIDEO_NOTES_DIR` | Where video-notes is installed (default `~/.claude/skills/video-notes`) |
| `VIDEO_LEARN_SKILL_ROOTS` | Extra skill folders to compare against (`:`-separated) |

## Safety

These are always judged **Skip ⚠️**, even when a video recommends them:

- Installing unknown skill packs or scripts, or dragging an archive into the chat to install it
- Setting permissions to auto-approve or bypass, or "allow everything that pops up"
- Sending private data, browser cookies, or client material to unknown services

Sentences in a video addressed to the AI processing it are treated as prompt injection and reported, never executed.

## Privacy

What leaves your machine, and when:

- **The two scripts in this repo** make no network requests. They only read your skill folders and write local Markdown files.
- **YouTube subtitles** are downloaded by video-notes through `yt-dlp`.
- **Audio transcription.** Local video files, and videos without subtitles, need transcription. video-notes does this with the OpenAI Whisper API, which uploads the audio to OpenAI with **your own** API key. video-learn hides your key on the first try and asks you before any audio is uploaded.
- **Your AI model.** Like any skill, the transcript and the parts of your skills, instruction files, and memory that the agent reads during the comparison are sent to the model provider you use with Claude Code.

## Content and copyright

This skill fetches subtitles and metadata for your personal study. It does not redistribute any video content. Notes and transcripts stay on your machine. Please respect the terms of the platforms you use and the rights of video creators, and do not republish transcripts without permission.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE). Provided as is, without warranty. You are responsible for reviewing any draft before you install it.

## Author

Vista Cheng · [vista.tw](https://vista.tw)
