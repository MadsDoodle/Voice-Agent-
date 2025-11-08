# 🎤 Voice Assistant

A simple but capable voice agent that can chat with you and perform tasks like opening websites, searching the web, and more.

## Features

- 🗣️ **Voice Chat**: Natural conversation using your voice
- 🌐 **Web Control**: Open websites by voice command
- 🔍 **Web Search**: Search and get spoken summaries
- ⏰ **Time/Date**: Ask for current time and date
- 🔄 **Repeat Actions**: "Do that again" to repeat last action
- 🎵 **Spotify** (optional): Control music playback
- 📝 **Google Docs** (optional): Voice dictation

## Quick Start

### 1. Install Dependencies

```bash
# Install Python requirements
pip install -r requirements.txt

# macOS: Install portaudio for PyAudio
brew install portaudio

# Linux: Install portaudio
sudo apt-get install portaudio19-dev

# Windows: PyAudio should install from pip
```

### 2. Configure (Optional)

```bash
# Copy environment template
cp .env.example .env

# Edit .env to add API keys (optional)
nano .env
```

### 3. Run

```bash
python src/main.py
```

## Usage

Just speak naturally! Here are some examples:

### Basic Commands
- "Open Google"
- "Open YouTube"
- "Search for best budget laptops"
- "What time is it?"
- "What's today's date?"
- "Help"
- "Exit" or "Goodbye"

### Conversation
- "Hello!"
- "How are you?"
- "Tell me about climate change"
- (Any general question)

### Advanced (when configured)
- "Play Bohemian Rhapsody on Spotify"
- "Pause music"
- "Start dictation in Google Docs"

## Project Structure

```
voice-buddy/
├── src/
│   ├── main.py              # Entry point
│   ├── runtime/
│   │   ├── audio_in.py      # Mic capture + VAD
│   │   ├── asr.py           # Speech-to-text
│   │   ├── tts.py           # Text-to-speech
│   │   ├── barge_in.py      # Interrupt handling
│   │   └── state.py         # Conversation memory
│   ├── nlu/
│   │   ├── rules.py         # Intent patterns
│   │   └── router.py        # Intent routing
│   ├── skills/
│   │   ├── browser.py       # Web control
│   │   ├── search.py        # Web search
│   │   ├── os_control.py    # System control
│   │   ├── spotify.py       # Spotify (optional)
│   │   └── gdocs.py         # Google Docs (optional)
│   ├── chat/
│   │   └── llm.py           # Chat responses
│   └── ui/
│       └── console.py       # Terminal UI
├── requirements.txt
├── .env.example
└── README.md
```

## Configuration Options

### LLM Providers

The assistant works out-of-the-box with simple rule-based responses. For better conversation, you can configure an LLM:

#### Option 1: OpenAI (Cloud)
```bash
pip install openai
# Add to .env: OPENAI_API_KEY=sk-...
# Set LLM_PROVIDER=openai in chat/llm.py
```

#### Option 2: Anthropic Claude (Cloud)
```bash
pip install anthropic
# Add to .env: ANTHROPIC_API_KEY=sk-ant-...
# Set LLM_PROVIDER=anthropic in chat/llm.py
```

#### Option 3: Ollama (Local, Free)
```bash
# Install Ollama: https://ollama.ai
ollama pull llama2  # or mistral, phi, etc.
pip install ollama
# Set LLM_PROVIDER=ollama in chat/llm.py
```

### Whisper Model Size

In `runtime/asr.py`, you can change the model:
- `tiny`: Fastest, least accurate
- `base`: Good balance (default)
- `small`: More accurate, slower
- `medium`: Very accurate, quite slow
- `large`: Best accuracy, very slow

### Microphone Sensitivity

If the assistant is too sensitive or not sensitive enough:

1. Edit `.env`: adjust `ENERGY_THRESHOLD`
2. Higher = less sensitive (ignore quiet sounds)
3. Lower = more sensitive (picks up everything)

## Optional Integrations

### Spotify

1. Create app at https://developer.spotify.com/dashboard
2. Install: `pip install spotipy`
3. Add credentials to `.env`
4. Uncomment Spotify code in `skills/spotify.py`

### Google Docs

1. Enable Google Docs API in Google Cloud Console
2. Download credentials.json
3. Install: `pip install google-api-python-client google-auth`
4. Uncomment code in `skills/gdocs.py`

## Troubleshooting

### No sound output
- Check TTS voices: `python -c "import pyttsx3; e=pyttsx3.init(); print(e.getProperty('voices'))"`
- Try different voice in `runtime/tts.py`

### Mic not working
- List devices: `python -c "import pyaudio; p=pyaudio.PyAudio(); [print(i, p.get_device_info_by_index(i)['name']) for i in range(p.get_device_count())]"`
- Set correct device in `.env`: `MIC_DEVICE_INDEX=X`

### Whisper too slow
- Use smaller model: change `base` to `tiny` in `runtime/asr.py`
- Or install with GPU support (requires CUDA)

### Assistant doesn't respond
- Check energy threshold (might be too high)
- Speak louder or adjust `ENERGY_THRESHOLD` in `.env`

## Development Milestones

- [x] M0: Basic voice chat (mic → ASR → LLM → TTS)
- [x] M1: Hands-free with VAD
- [x] M2: Basic commands (open, search, time)
- [x] M3: Web search skill
- [x] M4: Barge-in and memory
- [ ] M5: Spotify + Google Docs (optional, configure as needed)

## License

MIT - feel free to modify and use however you like!


Summary
Fixed the pyttsx3 initialization error on macOS by:

Added pyobjc>=10.1 to 
requirements.txt
 - Required for pyttsx3 to work on macOS
Upgraded pyobjc to version 12.0 to match pyttsx3's dependencies
Patched pyttsx3 driver file (
nsss.py
) with three fixes:
Added missing import objc statement
Replaced super() with objc.super() for proper Objective-C inheritance
Made VoiceAge and VoiceGender attributes optional (not available in newer macOS versions)
The application now starts successfully and is ready to listen for voice commands. To run it in the future, use:

bash
source env/bin/activate
export PYTHONPATH="$PWD/src:$PYTHONPATH"
python src/main.py
Or directly:

bash
PYTHONPATH="$PWD/src:$PYTHONPATH" ./env/bin/python src/main.py







Code