#Exercici 3: Cerca dicotòmica

llibres = [
    ["A Tale of Two Cities", "Charles Dickens"],
    ["Catcher in the Rye", "J.D. Salinger"],
    ["Don Quixote", "Miguel de Cervantes"],
    ["Harry Potter", "J.K. Rowling"],
    ["Moby Dick", "Herman Melville"],
    ["The Great Gatsby", "F. Scott Fitzgerald"],
    ["War and Peace", "Leo Tolstoy"]
]
llibre_autor_trobar =  ["Moby Dick", "Herman Melville"]

i = 0
while llibre_autor_trobar != llibres[i] and i < len(llibres):
    i += 1
if llibre_autor_trobar != llibres[i] or i == len(llibres):
    print("No s'ha trobat el llibre")
else:
    print(f"Llibre trobat a la posicio {i} de la llista")