import random

nomes = [
    "Ana", "Carlos", "Mariana", "Pedro", "Juliana",
    "Lucas", "Fernanda", "Rafael", "Camila", "Bruno",
    "Beatriz", "Thiago", "Gabriel", "Larissa", "Eduardo",
    "Patricia", "Renato", "Aline", "Victor", "Sabrina"
]

sobrenomes = [
    "Silva", "Souza", "Oliveira", "Santos", "Pereira",
    "Costa", "Rodrigues", "Almeida", "Nascimento", "Lima",
    "Araujo", "Carvalho", "Gomes", "Martins", "Barbosa",
    "Rocha", "Dias", "Mendes", "Freitas", "Ribeiro"
]

quantidade = 10000000

with open("nomes_ficticios.txt", "w", encoding="utf-8") as arquivo:
    for i in range(quantidade):
        nome_completo = f"{random.choice(nomes)} {random.choice(sobrenomes)}"
        arquivo.write(f"{nome_completo.split(' ')[0].upper()} {nome_completo.split(' ')[1].lower()} \n")

print(f"Arquivo com 10.000.000 de nomes gerado com sucesso!")
 