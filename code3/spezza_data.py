date = "24/11/2026"
day = date[0:2]
month = date[3:5]
year = date[6:10]
print("Giorno:", day)
print("Mese:", month)
print("Anno:", year)

position = date.find("/")
print("La prima barra è alla posizione", position)
