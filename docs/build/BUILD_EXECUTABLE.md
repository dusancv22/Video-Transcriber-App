# Building the Windows app

The app is packaged with PyInstaller using [`VideoTranscriber-Full.spec`](../../VideoTranscriber-Full.spec). It produces a one-folder build: an `.exe` next to an `_internal` folder with Python, Qt, PyTorch and the other libraries. A one-folder build starts much faster than a single-file `.exe`, which would unpack several gigabytes to a temp folder on every launch.

## Build

From the project folder, with the virtual environment set up as in the README:

```bat
venv\Scripts\activate
pip install -r requirements.txt
pyinstaller VideoTranscriber-Full.spec --clean --noconfirm
```

PyInstaller is already listed in `requirements.txt`.

The result is:

```
dist\VideoTranscriber\
  VideoTranscriber.exe
  _internal\
```

Ship the whole `dist\VideoTranscriber` folder. The `.exe` does not run on its own without `_internal`.

## What is and is not bundled

| Bundled | Not bundled |
|---|---|
| Python runtime, PyQt6, faster-whisper / CTranslate2, PyTorch, Transformers, pysubs2, langdetect data, app icons | FFmpeg: must be on the user's `PATH` |
| | Whisper models: downloaded from Hugging Face on first use (76 MB for `tiny` up to 2.9 GB for `large`) |
| | Translation models: downloaded per language pair on first use |

Models are cached in `%USERPROFILE%\.cache\huggingface`, so each one downloads only once.

## Size and timing (measured)

Measured on the development machine (Windows 10, PyInstaller 6.11.1, Python 3.13, `torch 2.7.1+cu118`):

| | Result |
|---|---|
| Build time (`--clean`) | 239 s and 280 s (two builds) |
| `dist\VideoTranscriber` folder | 4.9 GB, 4,932 files (PyTorch with CUDA libraries is 4.3 GB of that) |
| Zipped with Windows `tar -a` | 2.94 GB, 134 s to compress |

Most of the size is the CUDA build of PyTorch. Building from an environment with the CPU-only PyTorch (what `pip install -r requirements.txt` installs) gives a much smaller folder, but that build always runs on the CPU, because the app uses `torch.cuda.is_available()` to decide whether to use the GPU.

## Publishing a release

GitHub limits each release file to 2 GiB, and the GPU build zips to 2.94 GB. Releases therefore ship the GPU build as a **7-Zip multi-volume archive** with parts under 2 GiB, plus a checksum file.

### Make the archive

From the project folder, after building (7-Zip must be installed):

```bat
mkdir dist\release-v2.0.0
7z a -t7z -mx=1 -mmt=on -v1900m dist\release-v2.0.0\VideoTranscriber-v2.0.0-win64.7z dist\VideoTranscriber
7z t dist\release-v2.0.0\VideoTranscriber-v2.0.0-win64.7z.001
```

Then write the checksums (Git Bash):

```bash
cd dist/release-v2.0.0 && sha256sum VideoTranscriber-v2.0.0-win64.7z.0* > SHA256SUMS.txt
```

`-v1900m` makes 1900 MiB parts, safely under the limit, and `-mx=1` (fast compression) keeps packing quick. For the v2.0.0 build this produced two parts, `.001` at 1,992,294,400 bytes and `.002` at 369,319,283 bytes (2.36 GB in total), in 21 seconds on the development machine; `7z t` reported "Everything is Ok" for all 4,936 entries. `dist/` is gitignored, so the parts never end up in the repository.

### Attach to the GitHub release

Create the release with tag `v2.0.0` and attach every `VideoTranscriber-v2.0.0-win64.7z.0NN` part and `SHA256SUMS.txt`.

### Release note for v2.0.0

> Video Transcriber 2.0.0, a Windows desktop app that turns videos into clean text transcripts with Whisper, entirely on your own PC.
>
> **New since 1.0.0:** a redesigned interface; 45 selectable languages plus auto-detect; subtitle export (SRT, VTT, ASS) timed from word-level timestamps; optional subtitle translation with Helsinki-NLP models; WEBM and MP3 input; an option to save each transcript next to its source file; automatic levelling of quiet audio; and a ready-to-run Windows build.
>
> **Requirements:** Windows 10 or later (64-bit) and [FFmpeg](https://ffmpeg.org/download.html) on your `PATH`. An NVIDIA GPU is optional and much faster. The first transcription downloads the selected Whisper model (up to 2.9 GB for `large`), so it needs an internet connection and takes longer; after that the models are cached and the app works offline.
>
> **Install**
>
> 1. Download **all** `VideoTranscriber-v2.0.0-win64.7z.0NN` files below into the same folder. Every part is needed.
> 2. Optional: check the downloads against `SHA256SUMS.txt`. In PowerShell, in that folder: `Get-FileHash VideoTranscriber-v2.0.0-win64.7z.* -Algorithm SHA256`
> 3. Install [7-Zip](https://www.7-zip.org/) if you don't have it.
> 4. Right-click `VideoTranscriber-v2.0.0-win64.7z.001` and choose **7-Zip > Extract Here** (or open it in 7-Zip and click **Extract**). 7-Zip reads the other parts automatically.
> 5. Open the extracted `VideoTranscriber` folder and run `VideoTranscriber.exe`. Keep the `_internal` folder next to it.

## Checking a build

1. Run `dist\VideoTranscriber\VideoTranscriber.exe` and confirm the window opens.
2. Transcribe a short video you own, with and without **Export subtitles**.
3. Check `dist\VideoTranscriber\_internal\app_output.log` (the built app writes its log inside `_internal`) for errors, and for `Enhanced model loaded successfully on cuda` (GPU) or `on cpu`.

## Troubleshooting

- **The window does not open:** set `console=True` in the `EXE(...)` section of the spec, rebuild, and run the `.exe` from a terminal to see the error.
- **`No module named ...`:** add the module to `hiddenimports` in the spec, or add its package to the `collect_all` loop.
- **FFmpeg errors:** install FFmpeg and add its `bin` folder to `PATH`, then restart the app.
