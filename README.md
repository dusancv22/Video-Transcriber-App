# Video Transcriber App

A powerful desktop application that converts video files into accurate text transcripts using the Whisper AI model (via faster-whisper). Features a modern GUI built with PyQt6, batch processing, subtitle export with word-level timing, optional subtitle translation, and advanced text post-processing with filler word removal.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.7.0+-green.svg)
![Whisper](https://img.shields.io/badge/Whisper-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-purple.svg)

## ✨ Features

- **🎥 Multi-Format Support**: Process MP4, AVI, MKV, MOV, WEBM, and MP3 files
- **🚀 GPU Acceleration**: Automatic CUDA detection for 10-20x faster processing
- **📦 Batch Processing**: Queue multiple files for automated transcription
- **🌍 Language Selection**: 46 selectable languages plus robust auto-detect
- **📝 Subtitle Export**: Generate SRT, VTT, and ASS subtitles with word-level timestamps
- **🔄 Subtitle Translation**: Optional translation via Helsinki-NLP models
- **🧹 Advanced Text Processing**: 
  - Automatic filler word removal ("um", "uh", "like", "you know")
  - Smart punctuation and capitalization
  - Paragraph formatting for readability
- **🎧 Audio Quality Pass**: Quiet audio automatically detected and normalized before transcription
- **📊 Real-time Progress**: Track processing with time estimates and progress bars
- **⏸️ Pause/Resume**: Control processing without losing progress
- **🎨 Modern UI**: Clean, intuitive interface with drag-and-drop support

## 📥 Installation

### Option 1: Download Pre-built Executable (Windows)

1. Download the latest `VideoTranscriber.exe` from the [Releases](https://github.com/yourusername/video-transcriber/releases) page
2. Download Whisper model files (see [Model Setup](#model-setup) below)
3. Run `VideoTranscriber.exe`

### Option 2: Run from Source

#### Prerequisites
- Python 3.11 or higher
- NVIDIA GPU (optional, for faster processing)
- CUDA 11.8 or 12.1 (if using GPU)

#### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/video-transcriber.git
cd video-transcriber
```

#### Step 2: Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Install PyTorch with CUDA (for GPU support)
```bash
# For CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CUDA 12.1
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# For CPU only
pip install torch torchvision torchaudio
```

#### Step 5: Run the Application
```bash
python run.py
```

## 🎯 Model Setup

### Understanding Whisper Models

The app uses Whisper models via [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (CTranslate2 format). Each model size offers different trade-offs:

| Model | Parameters | Speed | Quality | Download Size |
|-------|------------|-------|---------|---------------|
| tiny  | 39M | Very Fast | Basic | ~75 MB |
| base  | 74M | Fast | Good | ~145 MB |
| small | 244M | Moderate | Better | ~485 MB |
| medium | 769M | Slow | Very Good | ~1.5 GB |
| large-v3 | 1550M | Very Slow | Best | ~3 GB |

### Automatic Model Download

On first use, the app automatically downloads the selected faster-whisper model from Hugging Face (requires internet connection). Models are cached locally, so subsequent runs work offline.

### Custom Model Folder (Offline Use)

If you have a pre-downloaded faster-whisper (CTranslate2) model, click **"Load Model Folder"** in the app and select the folder containing the model files. Note: legacy OpenAI `.pt` model files are **not** compatible with faster-whisper — if a `.pt` file is selected, the app falls back to downloading the equivalent faster-whisper model.

## 🚀 Usage Guide

### Basic Workflow

1. **Start the Application**
   - Run `VideoTranscriber.exe` or `python run.py`

2. **Configure Settings**
   - Select output directory for transcripts
   - Choose Whisper model size (larger = better quality, slower)
   - (Optional) Load custom model folder

3. **Add Videos**
   - Click "Add Files" to select videos
   - Or "Add Directory" to process entire folders
   - Or drag and drop files directly

4. **Process Videos**
   - Click "Start Processing"
   - Monitor progress in real-time
   - Pause/resume as needed

5. **Get Results**
   - Transcripts saved as `.txt` files (UTF-8)
   - Optional subtitles saved alongside as `.srt` / `.vtt` / `.ass` when "Export Subtitles" is enabled
   - Same filename as video, located in your selected output directory (or next to the source file)

### Advanced Features

#### GPU Acceleration
The app automatically detects and uses NVIDIA GPUs. Check status in console output:
- `Model loaded successfully on cuda` = GPU active ✅
- `Model loaded successfully on cpu` = CPU only ⚠️

#### Batch Processing Tips
- Queue processes videos in order (FIFO)
- Each video's transcript is saved immediately upon completion
- Failed videos don't stop the queue
- Time estimates improve as more videos are processed

#### Text Processing Options
The app automatically:
- Removes filler words while preserving meaning
- Adds proper punctuation and capitalization
- Creates readable paragraphs
- Fixes common transcription errors

## 🔧 Building from Source

### Creating Executable

1. **Install PyInstaller**
   ```bash
   pip install pyinstaller
   ```

2. **Run the Build**
   ```bash
   pyinstaller VideoTranscriber-Full.spec --clean
   ```

3. **Find Executable**
   - Located in `dist/`
   - Ready for distribution

### Customizing Build
Edit `VideoTranscriber-Full.spec` to:
- Add custom icon
- Include additional files
- Modify build options

## 🐛 Troubleshooting

### Common Issues

**"No model found" error**
- Ensure an internet connection is available for the first-run model download
- For offline use, point "Load Model Folder" at a folder containing a faster-whisper (CTranslate2) model

**Slow processing on CPU**
- Install CUDA-enabled PyTorch (see installation)
- Use smaller model (base or small)
- Check GPU is detected in console output

**"CUDA out of memory" error**
- Use smaller model
- Close other GPU applications
- Process shorter videos

**Transcription has repeated text**
- App includes automatic repetition removal
- Update to latest version
- Report persistent issues

### Performance Tips

1. **For Speed**: Use GPU + smaller models (base/small)
2. **For Quality**: Use large model with GPU
3. **For Long Videos**: Videos auto-split into segments
4. **For Batch Processing**: Queue overnight with large model

## 📁 Project Structure

```
video-transcriber/
├── src/
│   ├── ui/                     # GUI components (PyQt6)
│   ├── transcription/          # faster-whisper integration & pipeline
│   ├── audio_processing/       # FFmpeg conversion, audio optimization, VAD
│   ├── subtitles/              # SRT/VTT/ASS subtitle generation
│   ├── translation/            # Subtitle translation (Helsinki-NLP)
│   ├── post_processing/        # Text enhancement & export
│   ├── input_handling/         # File validation & queue management
│   ├── utils/                  # Logging & error handling
│   └── config/                 # Settings management
├── run.py                      # Application entry point
├── requirements.txt            # Python dependencies
└── VideoTranscriber-Full.spec  # PyInstaller configuration
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for the amazing transcription model
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) for the optimized inference engine
- [PyQt6](https://www.riverbankcomputing.com/software/pyqt/) for the GUI framework
- [FFmpeg](https://ffmpeg.org/) for audio extraction
- [PyTorch](https://pytorch.org/) for ML framework

## 💬 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/video-transcriber/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/video-transcriber/discussions)

## 🚀 Roadmap

- [x] Multiple language support (46 languages + auto-detect)
- [x] Export to SRT/VTT/ASS subtitles
- [x] Subtitle translation
- [ ] Support for more video formats
- [ ] Real-time transcription preview
- [ ] Speaker diarization
- [ ] Cloud processing option
- [ ] Integration with video editing software
