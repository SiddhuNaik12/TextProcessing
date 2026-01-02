# STEP 8: Full Text Processing Pipeline

import re

text = "Python is easy!!! Learning @python #is fun. Python learning is powerful."

print("Original Text:")
print(text)

# 1. Convert to lowercase
text = text.lower()

# 2. Remove special characters
text = re.sub(r"[^a-z\s]", "", text)

# 3. Tokenization
words = text.split()

# 4. Remove stop words
stop_words = ["is", "the", "and", "a", "an", "to", "in", "of"]
filtered_words = []

for word in words:
    if word not in stop_words:
        filtered_words.append(word)

# 5. Word count
word_count = {}

for word in filtered_words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# 6. Sort by frequency
def get_count(item):
    return item[1]

sorted_words = sorted(word_count.items(), key=get_count, reverse=True)

print("\nFinal Word Frequency (Sorted):")
print(sorted_words)
