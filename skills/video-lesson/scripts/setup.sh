#!/usr/bin/env bash
# One-time setup: Python env for narration + alignment, Node deps for the Remotion engine. Needs python3.10+ and node 18+.
# ffmpeg: the system one is used when there is one; otherwise a private copy is installed next to the venv (nothing system-wide).
set -e
S="$(cd "$(dirname "$0")/.." && pwd)"; PY="${VIDEO_LESSON_VENV:-$HOME/.cache/video-lesson/venv}"
for t in python3 node npm; do command -v "$t" >/dev/null 2>&1 || { echo "✗ missing: $t"; exit 1; }; done
[ -x "$PY/bin/python" ] || python3 -m venv "$PY"
"$PY/bin/python" -m pip --version >/dev/null 2>&1 || "$PY/bin/python" -m ensurepip >/dev/null
"$PY/bin/python" -m pip install -q kokoro faster-whisper soundfile numpy
if ! command -v ffmpeg >/dev/null 2>&1; then
  "$PY/bin/python" -m pip install -q imageio-ffmpeg
  B="$(dirname "$PY")/bin"; mkdir -p "$B"
  printf '#!/bin/sh\nexec "%s" "$@"\n' "$("$PY/bin/python" -I -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')" > "$B/ffmpeg"
  chmod +x "$B/ffmpeg"; echo "no system ffmpeg: private copy at $B/ffmpeg"
fi
(cd "$S/engine" && npm install --silent)
echo "ok: python at $PY, engine deps installed"
