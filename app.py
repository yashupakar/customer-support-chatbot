from flask import Flask, render_template, request, jsonify
import json
import nltk
from nltk.tokenize import word_tokenize
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

nltk.download('punkt')

# ✅ NEW: ticket storage
tickets = []

with open('knowledge.json') as f:
    knowledge = json.load(f)

def recognize_intent(user_input):
    tokens = word_tokenize(user_input.lower())
    for item in knowledge:
        for pattern in item['patterns']:
            pattern_tokens = word_tokenize(pattern.lower())
            if set(pattern_tokens).intersection(tokens):
                return item['response']
    return "Sorry, I don't understand your question. Can you rephrase it?"

@app.route('/')
def index():
    return render_template('chat.html')

# ✅ UPDATED CHAT FUNCTION
@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')

    if not user_input or not user_input.strip():
        return jsonify({'response': "Please enter a message."})

    response = recognize_intent(user_input)

    print(f"User: {user_input}")
    print(f"Bot: {response}")

    # ✅ NEW: ticket creation if chatbot fails
    if "don't understand" in response.lower():
        ticket = {
            "id": len(tickets) + 1,
            "query": user_input,
            "status": "pending"
        }
        tickets.append(ticket)

        return jsonify({
            'response': "I couldn't understand your query. A support ticket has been created.",
            'ticket_id': ticket["id"]
        })

    return jsonify({'response': response})

# ✅ NEW: API to view tickets
@app.route('/tickets', methods=['GET'])
def get_tickets():
    return jsonify(tickets)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0')
    