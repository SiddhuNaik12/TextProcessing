# STEP 3: Remove special characters using regex
import re
text = "Python is easy!!! Learning @python #is fun."
print("Original Text:")
print(text)
text=text.lower()
# Remove special characters (keep letters and spaces)
text=re.sub(r"[^a-z\s]","",text)
print("\nAfter removing special characters:")
print(text)

