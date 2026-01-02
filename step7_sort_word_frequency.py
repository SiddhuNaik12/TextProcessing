# STEP 7: Sort words by frequency

text = "python easy learning python fun python learning"

# Tokenization
words = text.split()

# Word count
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
#Sort by frequency (Highest first)
sorted_words=sorted(word_count.items(),key=lambda x:x[1],reverse =True)
print("word frequency:")
print(word_count)
print("\nSorted Word Frequency:")
print(sorted_words)