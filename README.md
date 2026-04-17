# 🎙️ R-Voice Translator

A voice-to-voice real-time translation app powered by a **Large Language Model (LLM)** backend.

## 🧠 How It Works

Unlike traditional translation APIs, this app uses **Google Gemini (LLM)** for translation — enabling context-aware, idiomatic translation across 100+ languages.

```
Microphone → Speech-to-Text → [Gemini LLM Translation] → Text-to-Speech → Speaker
```

## 🏗️ Architecture

| Layer | Technology |
|---|---|
| Frontend | React (voice_translator submodule) |
| Backend API | Flask (Python) |
| Translation Engine | **Google Gemini 1.5 Flash (LLM)** |
| Speech I/O | Web Speech API |

## 🚀 Running the Backend

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Gemini API key
```bash
# Get a free key at https://aistudio.google.com/app/apikey
export GEMINI_API_KEY="your-key-here"
```

### 3. Start the server
```bash
python app.py
```

The backend will run at `http://localhost:5000`.

## 📡 API Endpoints

### `GET /ping`
Health check.

### `POST /translate`
Translate text using the Gemini LLM.

**Request body:**
```json
{
  "text": "Hello, how are you?",
  "target_language": "German"
}
```

**Response:**
```json
{
  "translated_text": "Hallo, wie geht es Ihnen?"
}
```

## 💡 Why LLM for Translation?

- Handles **idioms and colloquial speech** naturally
- **Context-aware** — understands sentence meaning, not just words
- Works across **100+ languages** without explicit mapping
- Can be further prompted for **tone, formality, or domain-specific** translation

## 👩‍💻 Author

**Rishika Agarwal** — M.Sc. Computer Science  
[GitHub](https://github.com/Rishikathegenius)
