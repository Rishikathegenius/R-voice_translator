from flask import Flask, request, jsonify
from flask_cors import CORS
# --- CHANGE 1: Import the new library ---
from deep_translator import GoogleTranslator
import logging

# Set up basic logging
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
CORS(app)


# --- This test route is no longer needed but can be kept for future checks ---
@app.route('/ping', methods=['GET'])
def ping():
    app.logger.info("✅ Ping endpoint was hit successfully!")
    return jsonify({'message': 'pong!'})


@app.route('/translate', methods=['POST'])
def translate_text():
    app.logger.info("--- ✅ Received request for /translate ---")

    data = request.get_json()

    if not data or 'text' not in data or 'target_language' not in data:
        app.logger.warning("⚠️ Invalid input data received.")
        return jsonify({'error': 'Invalid input'}), 400

    text_to_translate = data['text']
    # The new library uses full language codes (e.g., 'en', 'de')
    target_language = data['target_language']

    try:
        app.logger.info(f"Attempting to translate '{text_to_translate}' to '{target_language}'...")

        # --- CHANGE 2: Use the new deep-translator library ---
        # We specify the source as 'auto' and the target as the language code.
        translated_text = GoogleTranslator(source='auto', target=target_language).translate(text_to_translate)

        app.logger.info(f"✅ Translation successful: '{translated_text}'")

        # Return the translated text as JSON
        return jsonify({'translated_text': translated_text})

    except Exception as e:
        app.logger.error(f"❌ An error occurred during translation: {e}", exc_info=True)
        return jsonify({'error': 'Translation failed on the server'}), 500


if __name__ in '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)