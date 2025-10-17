def calcular_media(saltos):
    a = saltos[0]
    b = saltos[1]
    c = saltos[2]
    d = saltos[3]
    e = saltos[4]

    maior = a
    if b > maior:
        maior = b
    if c > maior:
        maior = c
    if d > maior:
        maior = d
    if e > maior:
        maior = e

    menor = a
    if b < menor:
        menor = b
    if c < menor:
        menor = c
    if d < menor:
        menor = d
    if e < menor:
        menor = e

    soma = a + b + c + d + e
    media = (soma - maior - menor) / 3
    return media

maior_media = 0
vencedor = ""
numero_atletas = 3

for atleta_num in range(1, numero_atletas + 1):
    print("\nAtleta", atleta_num)
    nome = input("Nome do atleta: ")

    saltos = []
    contador = 1
    while contador <= 5:
        print("Digite o salto", contador, "(use ponto se for decimal):")
        entrada = input()
        numero_valido = True
        ponto = 0

        for letra in entrada:
            if not (letra >= '0' and letra <= '9'):
                if letra == '.' and ponto == 0:
                    ponto += 1
                else:
                    numero_valido = False

        if numero_valido and entrada != "":
            valor = float(entrada)
            if valor > 0:
                saltos.append(valor)
                contador += 1
            else:
                print("O número precisa ser maior que zero.")
        else:
            print("Entrada inválida. Digite apenas números positivos.")

    media = calcular_media(saltos)
    print("Média dos 3 melhores saltos de", nome, ":", media, "m")

    if media > maior_media:
        maior_media = media
        vencedor = nome

print("\n O vencedor foi", vencedor, "com média de", maior_media, "m.")

