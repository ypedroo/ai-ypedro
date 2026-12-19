# video-lesson

A ~4 min narrated, animated video of any concept or source (a topic, a link, a PDF, or a `lesson.html`), plus a theater page with chapters and concept markers.

```txt
/video-lesson what-is-an-eval
/video-lesson https://hamel.dev/blog/posts/evals/ --tts elevenlabs --voice <voice-id>
```

Output: `./lessons/<slug>/video.mp4` and `video.html`.

**Needs** Python 3.10+ and Node 18+. Run [`scripts/setup.sh`](scripts/setup.sh) once: a venv with Kokoro and faster-whisper, `npm install` in `engine/`, and a private ffmpeg when the system has none.

| Concern | How |
|---|---|
| Voice | Local Kokoro by default; any narrator is one `tts/<name>.py`; ElevenLabs with `--tts elevenlabs` and `ELEVENLABS_API_KEY` in your shell |
| Pronunciation | `tts/lexicon.json` maps a term to how Kokoro should read it in each language |
| Sync | faster-whisper word times, so animation follows any voice |
| Check | `scripts/review.sh` must exit 0 before the video is done |

## Source

Vendored from [YudiG12/ganeko-skills](https://github.com/YudiG12/ganeko-skills) `skills/beta/video-lesson` @ `187e040`, MIT (see [`LICENSE`](LICENSE)). The design decision behind the local voice and the alignment step is upstream's [ADR 003](https://github.com/YudiG12/ganeko-skills/blob/main/docs/adr/003-open-source-by-default.md).

Changed here:

| File | Change |
|---|---|
| `scripts/setup.sh` | Checks python3, node and npm first. Installs a private ffmpeg (`imageio-ffmpeg`, next to the venv) when none is on `PATH`. |
| `scripts/voice.sh`, `scripts/stage.sh` | Put that private ffmpeg at the end of `PATH`; `stage.sh` stops early when ffmpeg or the engine deps are missing. |
| `scripts/align.py` | Exits 1 below 90% of words heard, listing the unheard words by line. Upstream only failed below 60%. |
| `scripts/review.sh` | Still stretches are listed at -95 dB and 1.2 s, and saved to `review/still.txt`. Upstream's -70 dB also lists stretches where only a wire signal moves. Still not a failure: the approved example has 38 of them. |
| `scripts/blink.py` | Reads the frame rate from ffmpeg's output, so `ffprobe` is not needed. |
| `tts/kokoro.py`, `tts/lexicon.json` | Respells foreign terms before speaking; `--phonemes <lang> "<text>"` previews how a spelling will sound. |
| `SKILL.md` | Step 1 gains the digits and lexicon rule; step 2 states the 90% bar as an exit code. |

To update: diff this folder against upstream's, and re-apply the rows above.

Do not run upstream's `scripts/install.sh` with no arguments, or with `video-lesson`: it copies into `~/.claude/skills/video-lesson`, which is a symlink to this folder, and would overwrite these changes.

Renders with [Remotion](https://www.remotion.dev/license), free for individuals and companies up to 3 people. Fonts: SIL OFL 1.1. Voice: [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), Apache 2.0.
