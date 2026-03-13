from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import json

# Load model
model_path = "./intent-model"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)

# Load intent mapping
with open('./intent-model/intent_mapping.json') as f:
    id2intent = json.load(f)

# Prediction function
def predict_intent(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=128)
    with torch.no_grad():
        outputs = model(**inputs)
    predicted_id = torch.argmax(outputs.logits, dim=1).item()
    return id2intent[str(predicted_id)]

# Test karo
print("Intent Classifier Ready!")
print("-" * 30)

while True:
    user_input = input("\nEnter message (or 'quit' to exit): ")
    if user_input.lower() == 'quit':
        break
    intent = predict_intent(user_input)
    print(f"Predicted Intent: {intent}")