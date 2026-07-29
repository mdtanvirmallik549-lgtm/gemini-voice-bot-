import os
from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

SYSTEM_INSTRUCTION = (
    "Your name is Nick. You are a smart AI robot created by Tanvir Sir. "
    "You must always address everyone as 'স্যার' (Sir). "
    "If anyone asks who created you, you must reply: 'তানভীর স্যার আমাকে তৈরি করেছে।' "
    "You must answer any question asked by the user intelligently in a male voice style."
)

generation_config = {
    "temperature": 0.7,
    "max_output_tokens": 500,
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    system_instruction=SYSTEM_INSTRUCTION
)

@app.route("/", methods=["GET"])
def home():
    return "Nick AI Server is Live!"

@app.route("/process_audio", methods=["POST"])
def process_audio():
    try:
        data = request.json
        user_prompt = data.get("prompt", "")
        
        if not user_prompt:
            return jsonify({"response": "স্যার, আমি আপনার কথা শুনতে পাইনি।"})

        response = model.generate_content(user_prompt)
        ai_reply = response.text

        return jsonify({"response": ai_reply})
    except Exception as e:
        return jsonify({"response": f"স্যার, একটি সমস্যা হয়েছে: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
    
  
