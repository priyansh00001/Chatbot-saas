# # from datasets import load_dataset
# # import json

# # # Dataset load karo
# # dataset = load_dataset("clinc_oos", "plus")

# # # Intent names fetch karo
# # intent_names = dataset['train'].features['intent'].names

# # # Dataset ko sahi format mein convert karo
# # def convert_dataset(split):
# #     converted = []
# #     for example in dataset[split]:
# #         converted.append({
# #             "text": example['text'],
# #             "intent": intent_names[example['intent']]
# #         })
# #     return converted

# # # Convert karo
# # train_data = convert_dataset('train')
# # test_data = convert_dataset('test')

# # # JSON files mein save karo
# # with open('train_data.json', 'w') as f:
# #     json.dump(train_data, f, indent=2)

# # with open('test_data.json', 'w') as f:
# #     json.dump(test_data, f, indent=2)

# # print(f"Training examples: {len(train_data)}")
# # print(f"Testing examples: {len(test_data)}")
# # print("Sample example:")
# # print(train_data[0])

# # # ye next part hai 

# # # Kisi bhi intent ke examples dekho
# # def show_intent_examples(intent_name, count=5):
# #     examples = [x for x in train_data if x['intent'] == intent_name]
# #     print(f"\nIntent: {intent_name} — Total: {len(examples)} examples")
# #     for ex in examples[:count]:
# #         print(f"  → {ex['text']}")

# # # Ye intents dekho
# # show_intent_examples("translate")
# # show_intent_examples("weather")
# # show_intent_examples("set_alarm")
# # show_intent_examples("transfer")


# # # ye teesra hai 

# # all_intents = set(x['intent'] for x in train_data)
# # for intent in sorted(all_intents):
# #     print(intent)



# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# import random

# # 20 random intents select karo
# all_intents = list(set(x['intent'] for x in train_data))
# selected_intents = random.sample(all_intents, 20)

# print("Selected intents:")
# for intent in selected_intents:
#     print(f"  → {intent}")

# # Sirf inhi intents ka data filter karo
# filtered_train = [x for x in train_data if x['intent'] in selected_intents]
# filtered_test = [x for x in test_data if x['intent'] in selected_intents]

# # Save karo
# with open('filtered_train.json', 'w') as f:
#     json.dump(filtered_train, f, indent=2)

# with open('filtered_test.json', 'w') as f:
#     json.dump(filtered_test, f, indent=2)

# print(f"\nFiltered training examples: {len(filtered_train)}")
# print(f"Filtered testing examples: {len(filtered_test)}")

#---------------------------------------------------------------------------------------------------------------------------------------------

from datasets import load_dataset
import json
import random

# Load dataset
dataset = load_dataset("clinc_oos", "plus")
intent_names = dataset['train'].features['intent'].names

# Convert dataset to readable format
def convert_dataset(split):
    converted = []
    for example in dataset[split]:
        converted.append({
            "text": example['text'],
            "intent": intent_names[example['intent']]
        })
    return converted

train_data = convert_dataset('train')
test_data = convert_dataset('test')

# Select 45 random intents
all_intents = list(set(x['intent'] for x in train_data))
selected_intents = random.sample(all_intents, 50)

print("Selected intents:")
for intent in selected_intents:
    print(f"  -> {intent}")

# Filter dataset to selected intents only
filtered_train = [x for x in train_data if x['intent'] in selected_intents]
filtered_test = [x for x in test_data if x['intent'] in selected_intents]

# Save filtered data
with open('filtered_train.json', 'w') as f:
    json.dump(filtered_train, f, indent=2)

with open('filtered_test.json', 'w') as f:
    json.dump(filtered_test, f, indent=2)

print(f"\nFiltered training examples: {len(filtered_train)}")
print(f"Filtered testing examples: {len(filtered_test)}")
print(f"\nSample example:")
print(filtered_train[0])