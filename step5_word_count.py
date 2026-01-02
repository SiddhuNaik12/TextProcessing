# STEP 5: Word Count (Frequency)
text = "python is easy learning python is fun"
# Tokenization (from step 4)
words = text.split()

word_count = {}
for word in words:
    if word in word_count:
        word_count[word]+=1
    else:
        word_count[word]=1
print("Word Frequency:")
print(word_count)