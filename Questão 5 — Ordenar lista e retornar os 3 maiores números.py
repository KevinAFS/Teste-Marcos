def top_tres_maiores(numeros: list[int]):
    ordnum = sorted(numeros, reverse=True)
    return ordnum[:3]

list = [5, 42, 12, 9, 73, 51, 22]
result = top_tres_maiores(list)
print(result)