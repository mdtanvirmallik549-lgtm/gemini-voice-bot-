import os
from flask import Flask, request, send_file
import google.generativeai as genai
from gtts import gTTS

app = Flask(__name__)

GEMINI_API_KEY = "AQ.Ab8RN6I8iIDpwggcMHoOZXjtQh_TvNV8tbZvZr0BXS8sk74Vbg"
genai.configure(api_key=GEMINI_API_KEY)

@app.route("/", methods=["GET"])
def home():
    return "Gemini Voice Bot Server is Running!"

@app.route("/process_audio", methods=["POST"])
def process_audio():
    try:
        audio_file = request.files['audio']
        audio_path = "temp_input.wav"
        audio_file.save(audio_path)

        model = genai.GenerativeModel('gemini-1.5-flash')
        gemini_file = genai.upload_file(audio_path)
        
        response = model.generate_content([
            gemini_file, 
            "Listen to this audio carefully and give a short, direct, and conversational answer in Bengali."
        ])
        
        ai_response_text = response.text
        print("AI Response:", ai_response_text)

        tts = gTTS(text=ai_response_text, lang='bn')
        output_audio_path = "output.mp3"
        tts.save(output_audio_path)

        return send_file(output_audio_path, mimetype="audio/mp3")

    except Exception as e:
        print("Error:", str(e))
        return str(e), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
  
