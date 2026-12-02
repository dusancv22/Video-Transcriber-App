# Video Transcriber

A Windows desktop app that turns your videos into clean, readable transcripts on your own computer: batch processing, GPU support, nothing uploaded.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)
![Platform: Windows](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

<!-- TODO screenshot: hero.png - main window, 4 demo files queued, the first "Done" and the second "In progress" with its inline progress bar, ETA visible below the queue.
<img src="docs/images/hero.png" alt="Video Transcriber main window with four videos queued and one being transcribed, showing its progress and the estimated time remaining" width="100%">
-->

## What it does

Turning recorded video into text by hand is slow, and online transcription services mean uploading your recordings to someone else's servers. Video Transcriber runs OpenAI's Whisper speech recognition model locally: you queue up a batch of videos, press start, and get a tidy `.txt` transcript for each one, plus optional subtitle files. Your recordings never leave your computer.

**Download:** version 1.0.0 for Windows will be published on the [Releases page](https://github.com/dusancv22/Video-Transcriber-App/releases) as a multi-part 7-Zip archive, because the app with its GPU libraries is larger than GitHub's 2 GB file limit. To install it:

1. Download **all** `VideoTranscriber-v1.0.0-win64.7z.0NN` parts into the same folder.
2. Open the `.001` part with [7-Zip](https://www.7-zip.org/) and extract it; 7-Zip joins the parts automatically.
3. Run `VideoTranscriber\VideoTranscriber.exe`. You also need [FFmpeg](https://ffmpeg.org/download.html) on your `PATH`.

`SHA256SUMS.txt` on the release lets you check the downloads. Until the release is up, [run it from source](#getting-started).

## Features

- **Transcribe a whole batch in one go.** Add individual files or a folder (subfolders included), then let the queue run. A file that fails is marked and the rest keep going. Accepts MP4, AVI, MKV, MOV, WEBM and MP3.
- **Your files stay private.** Everything runs on your machine. The internet is only used to download speech and translation models the first time you need them; after that the app works offline.
- **Choose speed or accuracy.** Pick a Whisper model size from `tiny` to `large` (large-v3). The app uses an NVIDIA GPU automatically when CUDA is available, which is much faster than running on the CPU.
- **Transcripts that read like text, not a recording.** For English, filler words ("um", "uh", "you know") are removed, punctuation and capitalization are fixed, and the text is split into paragraphs. Other languages get basic formatting.
- **45 languages plus auto-detect.** Pick the spoken language or let the app detect it.
- **Subtitles when you need them.** Optionally export SRT, VTT and ASS subtitle files timed from word-level timestamps, with an adjustable line length.
- **Translated subtitles.** Optionally translate subtitles between English and Spanish, French, German, Italian, Portuguese, Russian, Chinese or Japanese, using Helsinki-NLP models that also run locally.
- **Stay in control of long jobs.** Each file shows its own progress, the batch shows an estimated time remaining, and you can pause and resume.

## Screenshots

<!-- TODO screenshot: settings.png - same window, "Export subtitles" and "Translate" ticked so the format and translation rows are visible, model dropdown open.
<img src="docs/images/settings.png" alt="Model size dropdown open, with subtitle formats and translation options shown" width="100%">
*Pick a model size and language, and optionally export subtitles and translate them.*
-->

<!-- TODO demo: demo.gif (15 s) - click "Add files", pick 2-3 demo videos, "Start processing", progress runs, open the finished transcript.
<img src="docs/images/demo.gif" alt="Adding videos, starting the batch, and opening the finished transcript" width="100%">
*From adding videos to a finished transcript.*
-->

## How it works

The window runs on the main thread. When you press **Start processing**, a background worker takes files from the queue one at a time and reports progress back through Qt signals, so the interface stays responsive. Each file goes through this pipeline:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/architecture-dark.png">
  <img src="docs/images/architecture-light.png" alt="Each queued file goes through FFmpeg to 16 kHz mono audio, is levelled if quieter than -24 LUFS and split into overlapping chunks if longer than 25 minutes, is transcribed by faster-whisper on the GPU or CPU, then merged and cleaned into name_transcript.txt. Subtitles in SRT, VTT or ASS are optional and can be translated." width="100%">
</picture>

- Long recordings are split into 25-minute chunks that overlap slightly, so no words are lost at the cut. The overlap is removed again when the chunks are merged.
- Subtitle cues that look like Whisper hallucinations (walls of repeated words) are dropped.
- Output files are UTF-8 with a byte-order mark, so non-English text opens correctly in Windows apps.
- The diagram's source is [`docs/diagrams/architecture.html`](docs/diagrams/architecture.html); see [`docs/diagrams/README.md`](docs/diagrams/README.md) to re-render it.

## Tech stack

| Area | Technology |
|---|---|
| Desktop UI | Python, PyQt6 |
| Speech recognition | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (Whisper on CTranslate2), default model large-v3 |
| Audio | FFmpeg (via ffmpeg-python), pydub |
| GPU detection, translation runtime | PyTorch |
| Subtitles | pysubs2 |
| Translation | Hugging Face Transformers, Helsinki-NLP MarianMT models |
| Tests and packaging | pytest, PyInstaller |

Built with AI-assisted development (Claude). Architecture, review and testing by Dusan.

## Getting started

### Prerequisites

- Windows 10 or 11 (developed and tested on Windows 10)
- Python 3.12 or newer (tested with 3.12 and 3.13)
- [FFmpeg](https://ffmpeg.org/download.html) on your `PATH`: `ffmpeg -version` should work in a new terminal
- Optional, for GPU acceleration: an NVIDIA GPU with a CUDA build of PyTorch (see below)
- Disk space for models: from about 76 MB (`tiny`) to 2.9 GB (`large`), measured from the local model cache

### Install and run

In Command Prompt:

```bat
git clone https://github.com/dusancv22/Video-Transcriber-App.git
cd Video-Transcriber-App
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

After the first install you can start the app by double-clicking `VideoTranscriber.bat` (shows a console window) or `VideoTranscriber.vbs` (no console window). Both use the `venv` folder.

The first transcription downloads the selected Whisper model from Hugging Face, so it takes longer. Models are cached in `%USERPROFILE%\.cache\huggingface` and reused after that.

### GPU acceleration (optional)

`pip install -r requirements.txt` installs the CPU-only build of PyTorch. To use an NVIDIA GPU, install a CUDA build of PyTorch with the command from the [PyTorch install selector](https://pytorch.org/get-started/locally/) (this project was developed with `torch 2.7.1+cu118`), and make sure the NVIDIA libraries faster-whisper needs are installed; see [faster-whisper's GPU notes](https://github.com/SYSTRAN/faster-whisper#gpu). The app checks for CUDA when it starts a batch and logs `Enhanced model loaded successfully on cuda` in `app_output.log` when the GPU is in use.

### Configuration

There are no environment variables or config files to set up. The choices you make in the window (model size, language, model folder) are saved to `%USERPROFILE%\.video_transcriber\settings.json`. The app writes a log to `app_output.log` in the project folder.

### Using the app

1. Click **Add files** or **Add folder** to fill the queue.
2. Click **Choose folder** next to Output, or tick **Save next to each source file**.
3. Pick a model size and a language (or leave **Auto-detect**).
4. Optional: tick **Export subtitles** to choose SRT, VTT or ASS, and **Translate** to translate them.
5. Click **Start processing**. Use **Pause** and **Resume** as needed.

Each video produces `<video name>_transcript.txt`, plus `<video name>_subtitle.srt` (or `.vtt` / `.ass`) when subtitles are enabled.

### Troubleshooting

- **FFmpeg not found:** install FFmpeg, add its `bin` folder to `PATH`, and open a new terminal.
- **Slow transcription:** check `app_output.log` for `on cpu`. Use a GPU (see above) or a smaller model such as `small`.
- **CUDA out of memory:** choose a smaller model or close other programs that use the GPU.

## Building the Windows app

The PyInstaller spec builds a one-folder app (faster to start than a single `.exe`). From the activated virtual environment (PyInstaller is in `requirements.txt`):

```bat
pyinstaller VideoTranscriber-Full.spec --clean --noconfirm
```

- **Output:** `dist\VideoTranscriber\VideoTranscriber.exe`, together with its `_internal` folder. Ship the whole `dist\VideoTranscriber` folder, zipped.
- **Size:** 4.9 GB unzipped and 2.94 GB zipped when built with the CUDA version of PyTorch (measured on the development machine). That is over GitHub's 2 GB limit per release file, so releases ship it as a multi-part 7-Zip archive; the build guide has the steps and the release note.
- **Not bundled:** FFmpeg must be on the user's `PATH`, and Whisper and translation models download on first use.

More detail in [`docs/build/BUILD_EXECUTABLE.md`](docs/build/BUILD_EXECUTABLE.md).

## Tests

```bat
pip install -r requirements-dev.txt
python -m pytest tests/
```

The suite (59 tests) covers audio conversion and overlap splitting (using a short MP3 fixture and FFmpeg), file validation, transcript clean-up, repetition and hallucination filters, merging of overlapping chunks, and subtitle translation with a stubbed model.

Two tests (`test_pipeline.py`, `test_queue.py`) load the real large-v3 model, which downloads about 2.9 GB the first time. They only run a full transcription if you place a sample video at `tests/test_transcription/test_files/test video - Copy.mp4`; otherwise they only check that the pipeline starts.

## Project structure

```
src/
  ui/                 PyQt6 window, background worker, theme
  transcription/      pipeline and faster-whisper model manager
  audio_processing/   FFmpeg conversion, loudness pass, splitting, voice activity detection
  post_processing/    transcript clean-up and chunk merging
  subtitles/          SRT/VTT/ASS generation
  translation/        subtitle translation (Helsinki-NLP)
  input_handling/     file validation and the processing queue
  config/             saved user settings
tests/                pytest suite, mirrors src/
docs/                 architecture notes, build guide, project history
assets/               app icon
run.py                entry point
VideoTranscriber-Full.spec   PyInstaller build
```

## Status and roadmap

**Works today:** everything listed under Features, tested on Windows 10 with an NVIDIA GPU.

**Known limitations:**

- Text clean-up (filler words, punctuation, paragraphs) only runs on English transcripts.
- Translation only works between English and the eight languages listed above.
- The **Load model folder** button only recognizes OpenAI `.pt` model files, which faster-whisper cannot use, so the app downloads the matching faster-whisper model instead. Loading a pre-downloaded faster-whisper model from a folder is not supported yet.

**Planned:**

- Drag-and-drop files onto the window
- Loading a local faster-whisper model folder, for fully offline installs
- A published Windows release
- Speaker labels (who said what)

## License

MIT. See [`LICENSE`](LICENSE).

---

Built by Dusan Cvetković. I build websites and small apps for businesses. [Hire me on Upwork](https://www.upwork.com/freelancers/~0179899f9004c4dd00).
