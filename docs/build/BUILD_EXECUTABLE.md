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

GitHub limits each release file to 2 GB, so the 2.94 GB zip of the GPU build cannot be attached as one file. Options:

1. Attach a CPU-only build, and point GPU users to running from source.
2. Split the GPU build into parts under 2 GB (for example a 7-Zip multi-volume archive) and attach every part, with extraction steps in the release note.
3. Host the large archive elsewhere and link to it from the release.

Whichever you choose, the release note should say:

- Windows 10 or later, 64-bit
- FFmpeg must be installed and on `PATH`
- The first transcription downloads the selected Whisper model (up to 2.9 GB for `large`), so the first run needs an internet connection and takes longer
- GPU acceleration needs an NVIDIA GPU (GPU build only)

## Checking a build

1. Run `dist\VideoTranscriber\VideoTranscriber.exe` and confirm the window opens.
2. Transcribe a short video you own, with and without **Export subtitles**.
3. Check `dist\VideoTranscriber\_internal\app_output.log` (the built app writes its log inside `_internal`) for errors, and for `Enhanced model loaded successfully on cuda` (GPU) or `on cpu`.

## Troubleshooting

- **The window does not open:** set `console=True` in the `EXE(...)` section of the spec, rebuild, and run the `.exe` from a terminal to see the error.
- **`No module named ...`:** add the module to `hiddenimports` in the spec, or add its package to the `collect_all` loop.
- **FFmpeg errors:** install FFmpeg and add its `bin` folder to `PATH`, then restart the app.
