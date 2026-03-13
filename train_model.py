# from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments, Trainer
# from datasets import Dataset
# import json
# import torch

# # Load filtered data
# with open('filtered_train.json') as f:
#     train_data = json.load(f)

# with open('filtered_test.json') as f:
#     test_data = json.load(f)

# # Intent to number mapping
# intents = list(set(x['intent'] for x in train_data))
# intent2id = {intent: i for i, intent in enumerate(intents)}
# id2intent = {i: intent for intent, i in intent2id.items()}

# print(f"Total intents: {len(intents)}")

# # Convert to HuggingFace Dataset format
# def prepare_data(data):
#     return Dataset.from_list([
#         {"text": x['text'], "label": intent2id[x['intent']]}
#         for x in data
#     ])

# train_dataset = prepare_data(train_data)
# test_dataset = prepare_data(test_data)

# # Load DistilBERT - lightweight model, CPU friendly
# model_name = "distilbert-base-uncased"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(
#     model_name,
#     num_labels=len(intents)
# )

# # Tokenize data
# def tokenize(batch):
#     return tokenizer(batch['text'], truncation=True, padding=True, max_length=128)

# train_dataset = train_dataset.map(tokenize, batched=True)
# test_dataset = test_dataset.map(tokenize, batched=True)

# # Training configuration
# training_args = TrainingArguments(
#     output_dir="./intent-model",
#     num_train_epochs=3,
#     per_device_train_batch_size=16,
#     per_device_eval_batch_size=16,
#     eval_strategy="epoch",
#     save_strategy="epoch",
#     logging_steps=50,
#     load_best_model_at_end=True,
# )

# # Trainer
# trainer = Trainer(
#     model=model,
#     args=training_args,
#     train_dataset=train_dataset,
#     eval_dataset=test_dataset,
# )

# print("Training starting...")
# trainer.train()

# # Save model and intent mapping
# model.save_pretrained("./intent-model")
# tokenizer.save_pretrained("./intent-model")

# import json
# with open('./intent-model/intent_mapping.json', 'w') as f:
#     json.dump(id2intent, f)

# print("Training complete! Model saved.")



#---------------------------------------------------------------------------------------------------------------------------------------------------------------------

from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments, Trainer, DataCollatorWithPadding
from datasets import Dataset
import json

# Load filtered data
with open('filtered_train.json') as f:
    train_data = json.load(f)

with open('filtered_test.json') as f:
    test_data = json.load(f)

# Intent to number mapping
intents = list(set(x['intent'] for x in train_data))
intent2id = {intent: i for i, intent in enumerate(intents)}
id2intent = {i: intent for intent, i in intent2id.items()}

print(f"Total intents: {len(intents)}")

# Load DistilBERT
model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=len(intents)
)

# Tokenize data
def tokenize(batch):
    return tokenizer(
        batch['text'],
        truncation=True,
        max_length=128
    )

# Convert to HuggingFace Dataset format
def prepare_data(data):
    return Dataset.from_list([
        {"text": x['text'], "label": intent2id[x['intent']]}
        for x in data
    ])

train_dataset = prepare_data(train_data).map(tokenize, batched=True)
test_dataset = prepare_data(test_data).map(tokenize, batched=True)

# Data collator handles padding automatically
data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

# Training configuration
training_args = TrainingArguments(
    output_dir="./intent-model",
    num_train_epochs=3,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    eval_strategy="epoch",
    save_strategy="epoch",
    logging_steps=50,
    load_best_model_at_end=True,
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=test_dataset,
    data_collator=data_collator,
)

print("Training starting...")
trainer.train()

# Save model and intent mapping
model.save_pretrained("./intent-model")
tokenizer.save_pretrained("./intent-model")

with open('./intent-model/intent_mapping.json', 'w') as f:
    json.dump(id2intent, f)

print("Training complete! Model saved.")