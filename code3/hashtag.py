import re

text = 'Oggi #python è bellissimo. Sto imparando #regex '
text = text + 'con #python4e. Qualche hashtag si ripete: '
text = text + '#python è ovunque, anche #programmazione conta.'

hashtags = re.findall(r'#[a-zA-Z0-9]+', text)
unique = []
for word in hashtags:
    if word not in unique:
        unique.append(word)
unique.sort()
print('Hashtag trovati:', len(hashtags))
print('Hashtag distinti:', unique)
