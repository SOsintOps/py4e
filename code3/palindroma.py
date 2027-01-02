word = input("Dammi la parola da analizzare: ")
word = word.lower()
is_palindrome = True
i = 0
while i < len(word):
    if word[i] != word[len(word) - 1 - i]:
        is_palindrome = False
    i = i + 1
if is_palindrome:
    print(word, "è palindroma")
else:
    print(word, "non è palindroma")
