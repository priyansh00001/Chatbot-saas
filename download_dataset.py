from datasets import load_dataset

dataset = load_dataset("clinc_oos", "plus")

# Intent number to name mapping
intent_names = dataset['train'].features['intent'].names
print("Saare intents —")
for i, name in enumerate(intent_names):
    print(f"{i}: {name}")