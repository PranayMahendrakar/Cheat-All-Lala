# Changelog

All notable changes to **Cheat All Lala** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2024-12-31

### 🎉 Initial Release

#### Added
- **Stealth Mode** - Complete invisibility from screen sharing using Windows API
- **Multi-Model AI Support**
  - OpenAI: GPT-4o, GPT-4o-mini, O1, O1-mini, GPT-4-turbo, GPT-3.5-turbo
  - Google Gemini: 2.5 Pro, 2.5 Flash, 2.0 Flash, 3 Pro Preview
- **System Audio Capture** - WASAPI Loopback for capturing interviewer's voice
- **Real-time Transcription** - OpenAI Whisper integration
- **Auto-Answer Mode** - Automatic response generation
- **Professional Chat UI** - Message bubbles with markdown rendering
- **Markdown Support**
  - Headers (H1-H4)
  - Bold, italic, code formatting
  - Bullet and numbered lists
  - Code blocks with syntax highlighting
  - Blockquotes
  - Horizontal rules
- **Theme System**
  - 6 preset themes (Midnight Pro, Obsidian, Forest, Purple, Ember, Light)
  - Custom color picker
  - Adjustable transparency (30-100%)
- **Interview Management**
  - Company/role context
  - Session logging with auto-save
  - Performance feedback generation
  - History viewer
- **Keyboard Shortcuts**
  - Ctrl+Shift+L: Toggle listening
  - Ctrl+Shift+A: Toggle auto-answer
  - Ctrl+Shift+Space: Re-answer last question
- **API Management**
  - Dual API key support (OpenAI + Gemini)
  - Test connection feature
  - Model selection dropdown
- **Export Ready** - Single-file .exe export support via auto-py-to-exe

#### Security
- API keys stored locally only
- No external data transmission except to AI APIs
- Screen capture protection via Windows API

---

## [Upcoming]

### Planned Features
- [ ] Voice output (TTS) for answers
- [ ] Custom prompt templates
- [ ] Interview type presets (Technical, Behavioral, etc.)
- [ ] Answer rating system
- [ ] Export interview transcript to PDF
- [ ] Multi-language support
- [ ] Claude AI integration
- [ ] Local LLM support (Ollama)

---

## Contributing

Have a feature request or found a bug? Please open an issue on GitHub!

---

Made with ❤️ by Pranay M
