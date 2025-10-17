from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
# For LLM integration, we'll use the OpenAI client
# Make sure to install it: pip install openai
from openai import OpenAI

load_dotenv()

app = Flask(__name__)

# Initialize OpenAI client
# The API key and base URL are pre-configured in environment variables
client = OpenAI()

@app.route('/')
def home():
    return 'Healthcare Symptom Checker API. Use /check_symptoms to post symptoms.'

@app.route('/check_symptoms', methods=['POST'])
def check_symptoms():
    data = request.get_json()
    symptoms = data.get('symptoms')

    if not symptoms:
        return jsonify({'error': 'Symptoms not provided'}), 400

    try:
        # LLM prompt for reasoning and suggestion generation
        llm_prompt = f"""
        Based on the following symptoms, suggest possible conditions and recommended next steps.
        Crucially, include a clear educational disclaimer that this information is for educational purposes only and not a substitute for professional medical advice.
        Symptoms: {symptoms}
        """

        # Call the LLM (e.g., OpenAI's GPT model)
        # Using a placeholder model, replace with actual model if needed
        response = client.chat.completions.create(
            model="gemini-2.5-flash", # Using gemini-2.5-flash as per environment variables
            messages=[
                {"role": "system", "content": "You are a helpful medical assistant providing educational information. Always include a disclaimer that your advice is not a substitute for professional medical advice."},
                {"role": "user", "content": llm_prompt}
            ]
        )

        llm_output = response.choices[0].message.content

        return jsonify({'result': llm_output})

    except Exception as e:
        app.logger.error(f"Error processing symptoms: {e}")
        return jsonify({'error': 'An internal server error occurred.'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

