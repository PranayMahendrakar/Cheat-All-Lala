# 🎯 Cheat All Lala - Pranay M

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

**The Ultimate Stealth Interview Assistant**

*Real-time AI-powered interview assistance that's completely invisible to screen sharing*

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Configuration](#-configuration) • [Export to EXE](#-export-to-exe)

</div>

---

## 🌟 Features

### 🔒 100% Stealth Mode
- **Invisible to ALL screen sharing** - Zoom, Google Meet, Microsoft Teams, Discord, etc.
- Uses Windows `SetWindowDisplayAffinity` API for hardware-level hiding
- Your interviewer will NEVER see this application

### 🎧 System Audio Capture
- **Captures interviewer's voice** directly from your speakers/headphones
- Uses WASAPI Loopback - no need for Stereo Mix or virtual audio cables
- Works with any audio output device

### 🤖 Multi-Model AI Support
| Provider | Models |
|----------|--------|
| **OpenAI** | GPT-4o, GPT-4o-mini, O1, O1-mini, GPT-4-turbo, GPT-3.5-turbo |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 3 Pro Preview |

### 💬 Smart Features
- **Auto-Answer Mode** - Automatically generates responses when questions are detected
- **Real-time Transcription** - Uses OpenAI Whisper for accurate speech-to-text
- **Chat History** - All Q&A preserved in scrollable, searchable format
- **Markdown Rendering** - Beautiful formatting for AI responses
- **Session Logging** - Auto-saves conversations with timestamps
- **Feedback Generation** - Get AI analysis of your interview performance

### 🎨 Professional UI
- **6 Premium Themes** - Dark, Light, Forest, Purple, Ember, Obsidian
- **Customizable Colors** - Pick any color for any element
- **Adjustable Transparency** - 30% to 100% opacity
- **Always-on-Top** - Pin window above all others

---

## 📋 Requirements

- **OS:** Windows 10/11 (64-bit)
- **Python:** 3.8 or higher
- **RAM:** 4GB minimum
- **Internet:** Required for AI API calls

---

## 🚀 Installation

### Step 1: Clone or Download

```bash
git clone https://github.com/PranayMahendrakar/cheat-all-lala.git
cd cheat-all-lala
```

Or download and extract the ZIP file.

### Step 2: Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install openai google-genai pyaudiowpatch numpy keyboard
```

### Step 4: Run the Application

```bash
python cheat_all_lala.py
```

---

## 📖 Usage

### First Launch

1. **Enter API Key** - You'll be prompted to enter your OpenAI or Gemini API key
2. **Configure Interview** - Set company name, role, and interview type
3. **Start Listening** - Click "🎧 Listen" to capture system audio

### Controls

| Button | Function |
|--------|----------|
| 🎧 **Listen** | Start/stop capturing system audio |
| 🤖 **Auto: ON/OFF** | Toggle automatic answer generation |
| 💬 **Answer** | Manually trigger answer for last question |
| 📌 **Pin** | Keep window always on top |
| 📊 **Feedback** | Generate interview performance analysis |
| 📜 **History** | View past interview sessions |
| 🔊 **Audio** | Select audio capture device |
| 🎨 **Theme** | Customize appearance |
| 🔑 **API** | Configure API keys and models |

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Shift+L` | Toggle listening |
| `Ctrl+Shift+A` | Toggle auto-answer |
| `Ctrl+Shift+Space` | Re-answer last question |

### Typing Questions

You can also type questions manually in the input box at the bottom and press Enter or click Send.

---

## ⚙️ Configuration

### API Keys

1. Click **🔑 API** button
2. Enter your API keys:
   - **OpenAI:** Get from [platform.openai.com](https://platform.openai.com)
   - **Gemini:** Get from [aistudio.google.com](https://aistudio.google.com)
3. Select your preferred provider and model
4. Click **🧪 Test** to verify connection
5. Click **✅ Save & Connect**

### Audio Device

1. Click **🔊 Audio** button
2. Select your speakers/headphones from the list
3. Devices marked with **[LOOPBACK]** are recommended

### Themes

1. Click **🎨 Theme** button
2. Choose a preset theme or customize colors
3. Adjust transparency with the slider
4. Click **✅ Apply & Save**

---

## 📦 Export to EXE

Create a standalone executable that runs without Python installed.

### Using auto-py-to-exe (Recommended)

1. Install auto-py-to-exe:
   ```bash
   pip install auto-py-to-exe
   ```

2. Launch it:
   ```bash
   auto-py-to-exe
   ```

3. Configure settings:
   - **Script Location:** Select `cheat_all_lala.py`
   - **Onefile:** ✅ One File
   - **Console Window:** ✅ Window Based (hide console)
   - **Icon:** Select your `.ico` file (optional)
   - **Additional Files:** Not needed (everything is embedded)

4. Click **CONVERT .PY TO .EXE**

### Using PyInstaller

```bash
pyinstaller --onefile --windowed --icon=your_icon.ico cheat_all_lala.py
```

The executable will be in the `dist` folder.

---

## 📁 Project Structure

```
cheat-all-lala/
├── cheat_all_lala.py      # Main application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── LICENSE                # MIT License
└── assets/
    └── icon.ico           # Application icon (optional)
```

### Data Storage

Configuration and logs are stored in:
```
C:\Users\{username}\.cheat_all_lala\
├── config.json            # Settings and API keys
└── sessions/              # Interview logs
    ├── Google_SDE_20241231_143052.json
    └── Amazon_PM_20241230_091522.json
```

---

## 🔧 Troubleshooting

### "No audio detected"

1. Make sure your speakers/headphones are playing audio
2. Click **🔊 Audio** and select the correct device
3. Look for devices with **[LOOPBACK]** tag
4. Try running as Administrator

### "API key invalid"

1. Check your API key is correct (no extra spaces)
2. Verify your OpenAI/Gemini account has credits
3. Click **🧪 Test** to see detailed error message

### "Window still visible in screen share"

1. Make sure you're on Windows 10/11
2. Run the application as Administrator
3. Restart the application
4. Some very old screen sharing software may not respect the API

### "Transcription not working"

1. OpenAI API key is required for Whisper transcription
2. Check your internet connection
3. Verify the audio device is capturing sound

---

## 🛡️ Privacy & Security

- **API keys** are stored locally in `config.json`
- **No data** is sent to any server except OpenAI/Google APIs
- **Interview logs** are stored only on your computer
- **Stealth mode** ensures the app is invisible to screen recording

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Pranay Mahendrakar**

- GitHub: [@PranayMahendrakar](https://github.com/PranayMahendrakar)
- LinkedIn: [Pranay Mahendrakar](https://linkedin.com/in/pranaymahendrakar)

---

## 🙏 Acknowledgments

- OpenAI for GPT and Whisper APIs
- Google for Gemini API
- The Python community for amazing libraries

---

## ⚠️ Disclaimer

This tool is intended for educational and practice purposes only. Use responsibly and ethically. The author is not responsible for any misuse of this software.

---

<div align="center">

**⭐ If you find this useful, please star the repository! ⭐**

Made with ❤️ by Pranay M

</div>
