# actions/actions.py
import os
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

import openai

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = OPENAI_API_KEY

class ActionHandleOutOfScope(Action):
    def name(self) -> Text:
        return "action_handle_out_of_scope"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        last_user_msg = tracker.latest_message.get("text")
        system_prompt = (
            "You are a customer support assistant for AcmeShop. "
            "Be helpful, concise and polite. If the message concerns an order or account, ask for order ID. "
        )
        # Build conversation context
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": last_user_msg}
        ]

        try:
            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",  # replace with available model like gpt-4o or gpt-4o-mini
                messages=messages,
                max_tokens=200,
                temperature=0.2,
            )
            assistant_reply = resp["choices"][0]["message"]["content"].strip()
        except Exception as e:
            assistant_reply = (
                "Sorry, I'm having trouble accessing our smart assistant right now. "
                "Please rephrase or ask a simpler question."
            )
            print("OpenAI error:", e)

        dispatcher.utter_message(text=assistant_reply)
        return []
