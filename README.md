# AI Customer Support Chatbot with Ticket System

An AI-powered customer support chatbot built using Flask and NLP techniques.  
The system can answer user queries and automatically generate support tickets for unresolved issues.

---

## 🔧 Modifications
- Added ticket generation system for unresolved queries
- Implemented sentiment analysis using TextBlob
- Enhanced backend API using Flask
- Improved chatbot response handling

---

## 🚀 Features
- Interactive chat interface
- Intent recognition using NLTK tokenization
- Automatic ticket creation for unknown queries
- Sentiment analysis (positive / negative / neutral)
- JSON-based knowledge base
- REST API communication between frontend and backend

---

## 🧠 How it works
1. User enters message in UI
2. Request is sent to Flask API (`/chat`)
3. NLP processing matches intent
4. If matched → response returned
5. If not → ticket created with ID + sentiment

---

## 🛠 Tech Stack
- Python
- Flask
- NLTK
- TextBlob
- HTML, CSS, JavaScript

---

## 📦 Installation

```sh
git clone https://github.com/yashupakar/customer-support-chatbot.git
cd customer-support-chatbot
pip install -r requirements.txt
python app.py
