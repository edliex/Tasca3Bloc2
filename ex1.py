#Exercici 1: Ordenació de Qualificacions

################## Algorisme d’ordenació per inserció ##################
qualificacions = [8.8, 9.5, 7.0, 10.0, 9.3, 8.5, 7.4, 9.9, 9.2, 7.8]
i = 1
while i < len(qualificacions): 
    x = qualificacions[i]
    j = i - 1
    while j >=0 and qualificacions[j] > x:
        qualificacions[j+1] = qualificacions[j]
        j -= 1
    qualificacions[j+1] = x
    i += 1
print("----------------------------------------------")
print(f"Qualificacions ordenades amb algorisme d’ordenació per inserció: {qualificacions}")
print("----------------------------------------------")

################## Algorisme d’ordenació del nan (gnom) ##################

qualificacions2 = [8.8, 9.5, 7.0, 10.0, 9.3, 8.5, 7.4, 9.9, 9.2, 7.8]
pos = 0
while pos < len(qualificacions2):
    if pos == 0 or qualificacions2[pos] >= qualificacions2[pos-1]:
        pos += 1
    else:
        val1 = qualificacions2[pos]
        val2 = qualificacions2[pos-1]
        qualificacions2[pos] = val2
        qualificacions2[pos-1] = val1
        pos -= 1
print(f"Qualificacions ordenades amb algorisme d’ordenació del nan (gnom): {qualificacions}")
print("----------------------------------------------")
