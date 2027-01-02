import re

addresses = [
    "Via Roma 12, 20100 Milano",
    "Piazza Garibaldi 3, 40121 Bologna",
    "Corso Italia, Napoli (senza CAP)",
    "Viale Europa 8, 00144 Roma",
]

for address in addresses:
    zip_code = re.findall(r'\b[0-9][0-9][0-9][0-9][0-9]\b', address)
    if len(zip_code) > 0:
        print(address, '->', zip_code[0])
    else:
        print(address, '-> nessun CAP trovato')
