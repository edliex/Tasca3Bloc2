#Exercici 2: Ordenació d'Edats

################## Algorisme d’ordenació de la bombolla ##################
participants = [
    ["Joan", 22],
    ["Maria", 45],
    ["Carlos", 38],
    ["Anna", 19],
    ["Pere", 56],
    ["Laura", 24],
    ["Enric", 12],
    ["Sònia", 27],
    ["David", 31],
    ["Elena", 18],
    ["Ricard", 42]
]
n = len(participants)
intercanvi = True
while intercanvi:
    intercanvi = False
    for i in range(1, n):
        if participants[i][1] < participants[i-1][1]:
            val1 = participants[i]
            val2 = participants[i-1]
            participants[i] = val2
            participants[i-1] = val1
            intercanvi = True
    n -= 1
print("Participants ordenats per l'algorisme d’ordenació de la bombolla:")
for persona in participants:
    print(persona)