with open ('nomes_ficticios.txt', 'r', encoding='utf-8') as arquivo_entrada:
    
    nomes = arquivo_entrada.readlines()

nomes.sort()

with open('nomes_organizados.txt', 'w', encoding='utf-8') as arquivo_saida:
    for nome in nomes:
        arquivo_saida.write(nome.strip().lower() + "\n")

print("Arquivo criado com êxito!!")