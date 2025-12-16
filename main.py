import random
from collections import defaultdict

# -----------------------------
# Load Corpus
# -----------------------------
def load_corpus(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read().lower()
    return text.split()

# -----------------------------
# Build Bigram Model
# -----------------------------
def build_bigram_model(words):
    model = defaultdict(list)
    for i in range(len(words) - 1):
        model[words[i]].append(words[i + 1])
    return model

# -----------------------------
# Predict Next Word
# -----------------------------
def predict_next_word(model, user_text):
    tokens = user_text.lower().split()
    last_word = tokens[-1]

    if last_word in model:
        return random.choice(model[last_word])
    else:
        return "No prediction available"

# -----------------------------
# Add Custom Sentence
# -----------------------------
def add_custom_sentence(sentence, words, model):
    new_words = sentence.lower().split()
    words.extend(new_words)

    for i in range(len(new_words) - 1):
        model[new_words[i]].append(new_words[i + 1])

# -----------------------------
# Main Program
# -----------------------------
def main():
    words = load_corpus("corpus.txt")
    model = build_bigram_model(words)

    print("🔮 Predictive Text Generator")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("Enter text: ")

        if user_input.lower() == "exit":
            print("Program terminated.")
            break

        prediction = predict_next_word(model, user_input)
        print("➡️ Predicted next word:", prediction)

        choice = input("Do you want to add a custom sentence? (yes/no): ").lower()
        if choice == "yes":
            sentence = input("Enter your sentence: ")
            add_custom_sentence(sentence, words, model)
            print("✅ Sentence added successfully!\n")

if __name__ == "__main__":
    main()
