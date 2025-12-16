📞 Customer Support Chatbot

A simple AI-powered customer support chatbot that answers user queries in real time using Rasa NLP, custom actions, and a Streamlit web interface.
The bot handles common support queries like product information, refunds, shipping status, and issue reporting.
For queries it cannot understand, it uses an AI fallback (OpenAI GPT) to generate helpful responses.

🚀 Key Features

Understands user intents (refunds, shipping, issues, product info)

Provides automated FAQ responses

Smart fallback using OpenAI for unknown queries

Clean chat interface built using Streamlit

Trained using a Customer Support Conversations dataset

🛠️ Tools Used

Rasa – NLP & dialogue management

Python – Backend

OpenAI GPT – fallback responses

Streamlit – frontend UI

Kaggle Dataset – customer support conversations

▶️ What This Project Does

Takes a customer query

Predicts the intent using Rasa

Responds with the correct support message

If unsure → sends query to GPT for a smart fallback

Displays the chat in a simple Streamlit UI