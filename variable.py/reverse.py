og_word=input("Enter a word you want to reverse: ")
new_word=" "
for i in og_word:
    new_word=i+new_word
print("The original word is: ", og_word)
print("The reversed word is: ", new_word)