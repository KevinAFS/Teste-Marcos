import csv

def criar_pessoa(nome: str, idade: int, id: int):
    return {"id": id, "nome": nome, "idade": idade}

def ler_gostos_csv(caminho_csv):
    gostos = []
    with open(caminho_csv, newline='', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            gostos.append({
                "id": int(linha["id"]),
                "gostos": [g.strip() for g in linha["gostos"].split(",")]
            })
    return gostos

def adicionar_gostos(pessoas: list, gostos: list):
    map = {item["id"]: item["gostos"] for item in gostos}
    result = []
    for pessoa in pessoas[:5]:
        id_pessoa = pessoa["id"]
        pessoa["gostos"] = map.get(id_pessoa, [])
        result.append(pessoa)
    
    return result

pessoas = [
    criar_pessoa("Marcos", 28, 1),
    criar_pessoa("Ana", 24, 2),
    criar_pessoa("Carlos", 30, 3),
    criar_pessoa("Julia", 22, 4),
    criar_pessoa("Pedro", 27, 5),
    criar_pessoa("Laura", 26, 6)
]

gostos = [
    {"id": 1, "gostos": ["Música", "Futebol"]},
    {"id": 2, "gostos": ["Leitura", "Cinema"]},
    {"id": 3, "gostos": ["Viagem"]},
    {"id": 4, "gostos": ["Dança", "Esportes"]},
    {"id": 5, "gostos": ["Tecnologia", "Culinária"]},
    {"id": 6, "gostos": ["Moda"]}
]

result = adicionar_gostos(pessoas, gostos)
print (result)