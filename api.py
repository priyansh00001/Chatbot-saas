from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import json
import re
from responses import intent_responses
from actions import execute_action

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model once at startup
print("Loading model...")
model_path = "./intent-model"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)

with open('./intent-model/intent_mapping.json') as f:
    id2intent = json.load(f)

print("Model ready!")

# Request format
class ChatRequest(BaseModel):
    message: str
    user_id: str
    timestamp: float = None

# Predict intent
def predict_intent(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=128)
    with torch.no_grad():
        outputs = model(**inputs)
    predicted_id = torch.argmax(outputs.logits, dim=1).item()
    return id2intent[str(predicted_id)]

# Extract city from message
def extract_city(message):
    message_lower = message.lower()
    patterns = [
        r"weather today in (\w+)",
        r"weather in (\w+)",
        r"weather of (\w+)",
        r"weather at (\w+)",
        r"weather for (\w+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, message_lower)
        if match:
            word = match.group(1).capitalize()
            skip_words = ["today", "now", "current", "the", "a"]
            if word.lower() not in skip_words:
                return word
    return "Hyderabad"

# Keyword override
def keyword_override(message):
    message_lower = message.lower()

    # Specific phrases pehle
    if "next joke" in message_lower or "another joke" in message_lower:
        return "tell_joke"
    if "next fact" in message_lower or "another fact" in message_lower:
        return "fun_fact"
    if "quit" in message_lower or "exit" in message_lower:
        return "goodbye"
    if "exchange rate" in message_lower or "currency" in message_lower:
        return "exchange_rate"

    # Generic keywords baad mein
    if "weather" in message_lower:
        return "weather"
    if "joke" in message_lower:
        return "tell_joke"
    if "fact" in message_lower:
        return "fun_fact"
    if "holiday" in message_lower:
        return "next_holiday"
    if "flip" in message_lower or "coin" in message_lower:
        return "flip_coin"
    if "bye" in message_lower or "goodbye" in message_lower:
        return "goodbye"
    if "hello" in message_lower or "hi" in message_lower or "hey" in message_lower:
        return "greeting"
    if "time" in message_lower or "date" in message_lower:
        return "date"
    if "timer" in message_lower:
        return "timer"
    if "definition" in message_lower or "meaning" in message_lower:
        return "definition"

    return None

# Routes
@app.get("/")
def home():
    return {"status": "Chatbot API is running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
def chat(request: ChatRequest):
    intent = keyword_override(request.message)
    if not intent:
        intent = predict_intent(request.message)

    if intent == "weather":
        city = extract_city(request.message)
        from actions import action_weather
        response = action_weather(city)
    else:
        response = execute_action(intent)

    if not response:
        response = intent_responses.get(intent, "I'm not sure how to help with that. Can you rephrase?")

    return {
        "user_id": request.user_id,
        "message": request.message,
        "intent": intent,
        "response": response
    }