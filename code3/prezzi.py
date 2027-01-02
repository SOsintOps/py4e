prices = {'pane': 2, 'latte': 1, 'uova': 3, 'pasta': 1}

to_buy = ['pane', 'uova', 'formaggio']

for item in to_buy:
    if item in prices:
        print(item, '->', prices[item], 'euro')
    else:
        print(item, '-> prezzo non trovato')

total = 0
for item in to_buy:
    total = total + prices.get(item, 0)

print('Totale articoli trovati:', total, 'euro')
