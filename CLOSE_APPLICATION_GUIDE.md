# 🔴 Close Application Commands
**Added:** January 28, 2026

---

## 🎯 Close Commands

### Close Specific Applications
```
✓ "Close notepad"
✓ "Close calculator"
✓ "Close paint"
✓ "Close word"
✓ "Close excel"
✓ "Close powerpoint"
✓ "Close chrome"
✓ "Close firefox"
✓ "Close edge"
✓ "Close opera"
✓ "Close vlc"
✓ "Close spotify"
✓ "Close teams"
✓ "Close discord"
✓ "Close telegram"
✓ "Close whatsapp"
```

### Close Active Window
```
✓ "Close"
✓ "Close window"
✓ "Close this"
→ Closes currently focused window (Alt+F4)
```

---

## 💻 Supported Applications

| Application | Command | Process |
|-------------|---------|---------|
| Notepad | "close notepad" | notepad.exe |
| Calculator | "close calculator" | calc.exe |
| Paint | "close paint" | mspaint.exe |
| Word | "close word" | winword.exe |
| Excel | "close excel" | excel.exe |
| PowerPoint | "close powerpoint" | powerpnt.exe |
| Chrome | "close chrome" | chrome.exe |
| Firefox | "close firefox" | firefox.exe |
| Edge | "close edge" | msedge.exe |
| Opera | "close opera" | opera.exe |
| VLC | "close vlc" | vlc.exe |
| Spotify | "close spotify" | spotify.exe |
| Teams | "close teams" | teams.exe |
| Discord | "close discord" | discord.exe |
| Telegram | "close telegram" | telegram.exe |
| WhatsApp | "close whatsapp" | whatsapp.exe |

---

## 🔧 How It Works

### Specific Application Close:
```
User: "Close notepad"
   ↓
JARVIS detects "close" + "notepad"
   ↓
Speaks: "Closing notepad"
   ↓
Uses taskkill command to force close notepad.exe
   ↓
Speaks: "Notepad closed successfully" or "Could not close notepad"
```

### Active Window Close:
```
User: "Close window"
   ↓
JARVIS detects "close" (no specific app)
   ↓
Uses Alt+F4 hotkey
   ↓
Currently focused window closes
```

---

## ✨ Features

✅ **Force Close** - Terminates application immediately (no save prompts)
✅ **Safe** - Won't crash if app not found
✅ **Fast** - Uses Windows taskkill command
✅ **Feedback** - Confirms success or failure with voice
✅ **Fallback** - Default to Alt+F4 if no app specified
✅ **Common Apps** - Supports 16+ popular applications

---

## 📋 Usage Examples

### Scenario 1: Close Notepad
```
You: "Close notepad"
JARVIS: "Closing notepad"
[notepad.exe is terminated]
JARVIS: "Notepad closed successfully"
```

### Scenario 2: Close Active Window
```
You: "Close"
[Uses Alt+F4 to close focused window]
JARVIS: "Window closed"
```

### Scenario 3: App Not Found
```
You: "Close spotify"
JARVIS: "Closing spotify"
[App not running]
JARVIS: "Could not close spotify. It might not be open."
```

### Scenario 4: Close Browser
```
You: "Close chrome"
JARVIS: "Closing chrome"
[chrome.exe is terminated]
JARVIS: "Chrome closed successfully"
```

---

## 🛠️ Technical Details

### Implementation:
- **Method:** Windows `taskkill` command with force flag (`/F`)
- **Thread Safe:** Runs in main automation thread
- **Fallback:** Uses Alt+F4 if app name not recognized
- **Error Handling:** Gracefully handles missing applications

### Command Structure:
```python
close_application(app_name):
  1. Normalize app name to lowercase
  2. Map app name to Windows process name
  3. Use taskkill /IM <process>.exe /F
  4. Return success/failure
```

---

## 🔐 Safety Notes

⚠️ **Force Close** - Applications closed immediately without save prompts
- Unsaved work in the application will be lost
- No chance to confirm closure
- Use with caution on applications with open documents

✅ **Safe to Use:**
- Chat applications (Discord, Teams, Telegram)
- Media players (VLC, Spotify)
- Browsers (Chrome, Firefox, Edge)

⚠️ **Be Careful With:**
- Word, Excel, PowerPoint (unsaved documents!)
- Any application with unsaved work

---

## 📝 Future Enhancements

Potential additions:
- "Close all" - Close all windows
- "Close and save" - Save before closing
- "Minimize" - Minimize application
- "Maximize" - Maximize application
- Custom app mappings

---

Generated: 2026-01-28
