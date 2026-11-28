# video-learn

**English** · [繁體中文](README.zh-TW.md)

A [Claude Code](https://claude.com/claude-code) skill that watches a tutorial video for you, then compares every technique in it against **what your setup already has**: your installed skills, your instruction files, and your agent's memory. You get a table that says what you already have, what is worth improving, and what is genuinely new.

It does **not** turn every video into a new skill. New skills only appear as drafts in a separate folder, and nothing is installed until you approve it.

## Why

"Watch a video, save it as a skill" sounds great until you have hundreds of skills. Every installed skill's description is loaded into each session, so piling up near-duplicates makes the agent pick the wrong one more often. And text from a stranger's video, written straight into a skill, becomes instructions your agent will follow later.

video-learn takes the opposite default:

- **Compare first.** Each technique is checked against installed skills, instruction files, and memory before it is judged. Hits are opened and read, not judged from a one-line description.
- **Four verdicts.** Already have / Improve / New / Skip, each with evidence.
- **Drafts, not installs.** Drafts live outside every skills folder, so the agent can never load an unapproved one. Each draft comes with an acceptance test.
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
| Notes | `~/video-learn/notes/<upload-date>-<slug>.md` |
| Transcript | `~/video-learn/notes/<upload-date>-<slug>-transcript.md` |
| Drafts (only if needed) | `~/video-learn/drafts/<date>-<slug>/` |
| Learning log | `~/video-learn/LEARNING-LOG.md` |

Change the base folder with `VIDEO_LEARN_HOME`, or set `VIDEO_LEARN_NOTES_DIR` / `VIDEO_LEARN_DRAFTS_DIR` individually (for example, point notes at an Obsidian vault).

## Safety

These are always judged **Skip ⚠️**, even when a video recommends them:

- Installing unknown skill packs or scripts, or dragging an archive into the chat to install it
- Setting permissions to auto-approve or bypass, or "allow everything that pops up"
- Sending private data, browser cookies, or client material to unknown services

Sentences in a video addressed to the AI processing it are treated as prompt injection and reported, never executed.

## Privacy

Everything runs on your machine. The two scripts in this repo only read your skill folders and write to a local Markdown file. They make no network requests.

Transcripts come from video-notes. It uses YouTube subtitles when available. For videos without subtitles it can fall back to the OpenAI Whisper API, which uploads the audio to OpenAI with **your own** API key. That fallback runs only if you set `OPENAI_API_KEY`.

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
