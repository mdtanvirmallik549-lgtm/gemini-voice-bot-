
  import os
from flask import Flask, request, jsonify, send_file
import google.generativeai as genai
from gtts import gTTS

app = Flask(__name__)

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

generation_config = {
    "temperature": 0.7,
    "max_output_tokens": 150,
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config
)

@app.route("/", methods=["GET"])
def home():
    return "Nick Robot Server is Running with Voice Support!"

@app.route("/process_audio", methods=["POST"])
def process_audio():
    try:
        data = request.json
        user_prompt = data.get("prompt", "Hello")
        
        response = model.generate_content(user_prompt)
        ai_reply = response.text.strip()
        print(f"AI Reply: {ai_reply}")
        
        tts = gTTS(text=ai_reply, lang='en', slow=False)
        audio_path = "response.mp3"
        tts.save(audio_path)
        
        return send_file(audio_path, mimetype="audio/mpeg")

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

