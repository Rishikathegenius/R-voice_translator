from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import logging
import os

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
CORS(app)

# ── LLM Configuration ──────────────────────────────────────────────────────────
# Using Google Gemini LLM for intelligent, context-aware translation.
# Set your API key via environment variable GEMINI_API_KEY
# Get a free key at: https://aistudio.google.com/app/apikey
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
genai.configure(api_key=GEMINI_API_KEY)
llm_model = genai.GenerativeModel("gemini-1.5-flash")
# ────────────────────────────────────────────────────────────────────────────────


@app.route('/ping', methods=['GET'])
def ping():
    app.logger.info("✅ Ping endpoint was hit successfully!")
    return jsonify({'message': 'pong!'})


@app.route('/translate', methods=['POST'])
def translate_text():
    app.logger.info("--- ✅ Received request for /translate ---")

    data = request.get_json()

    # Validate required fields
    if not data or 'text' not in data or 'target_language' not in data:
        app.logger.warning("⚠️ Invalid input data received.")
        return jsonify({'error': 'Invalid input'}), 400

    text_to_translate = data['text']
    target_language = data['target_language']

    try:
        app.logger.info(
            f"Translating '{text_to_translate}' → '{target_language}' via Gemini LLM..."
        )

        # ── LLM Prompt ─────────────────────────────────────────────────────────
        # We use a structured prompt so the LLM acts purely as a translator.
        # Unlike rule-based APIs, the LLM handles idioms, context, and informal
        # speech naturally across 100+ languages.
        prompt = (
            f"You are a professional translator. "
            f"Translate the following text into {target_language}. "
            f"Return ONLY the translated text — no explanations, no extra formatting.\n\n"
            f"Text to translate: {text_to_translate}"
        )

        response = llm_model.generate_content(prompt)
        translated_text = response.text.strip()
        # ───────────────────────────────────────────────────────────────────────

        app.logger.info(f"✅ LLM Translation successful: '{translated_text}'")
        return jsonify({'translated_text': translated_text})

    except Exception as e:
        app.logger.error(f"❌ Translation error: {e}", exc_info=True)
        return jsonify({'error': 'Translation failed on the server'}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
