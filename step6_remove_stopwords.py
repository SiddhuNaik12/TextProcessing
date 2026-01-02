# STEP 6: Remove Stop Words

text = "python is easy learning python is fun"

# Tokenization
words = text.split()

# Stop words list
stop_words = ["is", "the", "and", "a", "an", "to", "in", "of"]
filtered_words=[]
for word in words:
    if word not in stop_words:
        filtered_words.append(word)
print("Original words:")
print(words)
print("\nAfter Removing Stop Words:")
print(filtered_words)