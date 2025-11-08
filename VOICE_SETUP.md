# 🎙️ Voice Quality Setup Guide

## Improving AI Voice Quality

Your voice assistant now uses high-quality macOS voices for clearer, more natural speech.

### Quick Fix (Already Applied)

The system now automatically selects the best available voice on your Mac:
- **Samantha** (Premium female voice - most natural)
- **Alex** (Premium male voice - clear and professional)
- **Karen**, **Daniel**, **Fiona**, **Moira**, **Tessa** (Other quality options)

### Test All Available Voices

Run this command to hear all voices on your system:

```bash
python test_voices.py
```

This will play a sample with each voice so you can choose your favorite.

### Customize Voice Settings

Edit `.env` file to change voice preferences:

```bash
# TTS Voice settings
TTS_VOICE=Samantha      # Your preferred voice name
TTS_RATE=185            # Speech speed (150-200 recommended)
TTS_VOLUME=1.0          # Volume level (0.0 to 1.0)
```

### Recommended Settings

**For clearest speech:**
- Voice: `Samantha` or `Alex`
- Rate: `185` (natural conversational speed)
- Volume: `1.0` (maximum clarity)

**For faster responses:**
- Rate: `200-220` (faster but still clear)

**For slower, more deliberate speech:**
- Rate: `150-170` (easier to understand)

### Download Premium Voices (macOS)

macOS comes with premium voices, but you can download more:

1. Open **System Settings** → **Accessibility** → **Spoken Content**
2. Click **System Voice** → **Manage Voices**
3. Download premium voices like:
   - **Samantha (Enhanced)** - Best female voice
   - **Alex** - Best male voice
   - **Ava (Premium)** - Natural female voice
   - **Tom (Premium)** - Natural male voice

### Troubleshooting

**Voice sounds robotic:**
- Try `Samantha` or `Alex` voices
- Increase rate to 185-200 for more natural flow
- Make sure you've downloaded enhanced voices (see above)

**Voice is too fast/slow:**
- Adjust `TTS_RATE` in `.env` file
- Recommended range: 150-200

**Voice is too quiet:**
- Set `TTS_VOLUME=1.0` in `.env` file
- Check your system volume

### Apply Changes

After editing `.env`, restart the voice assistant:

```bash
python src/main.py
```

The new voice settings will be applied automatically!
