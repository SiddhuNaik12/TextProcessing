# STEP 2: Remove extra spaces and newlines
text="Python   is EASY!!!\nLearning python    is fun."
print("original text:")
print(text)
text=text.lower()
#Replace newline with space
text=text.replace("\n"," ")
#remove extra spaces
text=" ".join(text.split())
print("\nCleaned Text:")
print(text)