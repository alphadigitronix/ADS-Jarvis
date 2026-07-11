# Alpha Digitronix Jarvis

> Think • Build • Innovate — Your Personal AI Assistant

## Overview
Alpha Digitronix Jarvis is a powerful, cross-platform personal AI assistant that enables you to control your computer using voice commands, text input, and screen/camera vision capabilities. Built with cutting-edge AI technologies, it offers a wide range of features to boost your productivity and simplify your daily tasks.

## Key Features
- 👂 **Voice Interaction**: Real-time voice commands and audio responses
- 📝 **Text Input**: Type your commands for precise control
- 👁️ **Screen & Camera Vision**: Analyze your screen or camera feed using AI
- 🖥️ **Computer Control**: Open apps, manage files, and control your desktop
- 🌐 **Web Browsing**: Browse, search, and interact with websites automatically
- 📊 **Task Automation**: Execute multi-step autonomous tasks
- 💾 **Long-Term Memory**: Remembers user preferences and information over time
- 🎮 **Game Updates**: Update your games from Steam, Epic Games, and more
- 📅 **Reminders**: Schedule reminders using Windows Task Scheduler
- 📁 **File Management**: Create, read, edit, delete, and organize files
- 🌤️ **Weather Reports**: Get up-to-date weather information
- 🎥 **YouTube**: Play videos and get transcripts
- ✈️ **Flight Finder**: Search for flight information

## Tech Stack
| Component | Technology |
|-----------|------------|
| **Voice AI** | Google Gemini Live Audio |
| **LLM Backup** | OpenRouter Free Model Pool |
| **Desktop Control** | PyAutoGUI, Pywinauto |
| **Browser Automation** | Playwright |
| **Screen Capture** | MSS, OpenCV |
| **UI** | PyQt5 |
| **Audio** | SoundDevice, PyAudio |

## Getting Started

### Prerequisites
- **Python 3.10 or higher**
- **Windows OS** (primary target; macOS/Linux supported with partial functionality)
- **API Keys**:
  - Google AI Studio API Key (for Gemini Live & core functions)
  - OpenRouter API Key (optional backup)

### Installation
1. **Clone or Download** the project directory
2. **Navigate to the project folder**:
   ```powershell
   cd ADS-Jarvis
   ```
3. **Install Dependencies**:
   ```powershell
   python -m pip install -r requirements.txt
   playwright install
   ```

### Configuration
1. Copy `.env.example` to `.env`
2. Open `.env` and add your API keys:
   ```env
   GEMINI_API_KEY=YOUR_GEMINI_API_KEY
   OPENROUTER_API_KEY=YOUR_OPENROUTER_API_KEY_OPTIONAL
   ```
3. (Optional) The app will also use `config/api_keys.json` for backward compatibility if `.env` is not present

## Usage
Run the main application:
```powershell
python main.py
```

The UI will appear where you can:
- Click the **mic button** (or use **F4**) to toggle voice listening
- Type commands in the text input field
- Upload files for analysis
- View real-time activity logs at the bottom of the screen
- Toggle fullscreen using **F11**

## Project Structure
```
ADS-Jarvis/
├── actions/              # Individual tool implementations
├── agent/                # Task planning and execution
├── config/               # API keys and configuration
├── core/                 # System prompt and core logic
├── memory/               # Memory management system
├── main.py               # Main application entry point
├── ui.py                 # User interface
├── or_client.py          # OpenRouter API client
├── requirements.txt      # Project dependencies
└── setup.py              # Setup script
```

## License
This project is developed and maintained by **Alpha Digitronix Solutions**.

## Acknowledgments
- Inspired by JARVIS from Iron Man
- Built with Google Gemini and OpenRouter
- Uses open-source libraries from the Python ecosystem
