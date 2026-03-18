import random

# Read file
file = open("data.txt", "r")
text = file.read().lower()
file.close()

# Split into words
words = text.split()
# Create Markov dictionary
markov = {}

for i in range(len(words) - 1):
    word = words[i]
    next_word = words[i + 1]

    if word not in markov:
        markov[word] = []

    markov[word].append(next_word)

# Ask user for starting word
start_word = input("Enter starting word: ").lower()

if start_word not in markov:
    print("Word not found in dataset.")
else:
    current_word = start_word
    sentence = current_word.capitalize()

    for i in range(10):
        if current_word in markov:
            next_word = random.choice(markov[current_word])
            sentence = sentence + " " + next_word
            current_word = next_word
        else:
            break

    print("Generated Sentence:")
    print(sentence)