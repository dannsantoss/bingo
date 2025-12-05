import random

MAX_BOLAS = 75
COLUNAS = ['B', 'I', 'N', 'G', 'O']

numeros_sorteados = set()


# 
def sortear_bola():
    if len(numeros_sorteados) == MAX_BOLAS:
        return None

    while True:
        numero = random.randint(1, MAX_BOLAS)
        if numero not in numeros_sorteados:
            numeros_sorteados.add(numero)
            return numero


def criar_cartela():
    cartela = {
        'B': sorted(random.sample(range(1, 16), 5)),
        'I': sorted(random.sample(range(16, 31), 5)),
        'N': sorted(random.sample(range(31, 46), 4)) + ["LIVRE"],
        'G': sorted(random.sample(range(46, 61), 5)),
        'O': sorted(random.sample(range(61, 76), 5))
    }

    cartela['N'].insert(2, cartela['N'].pop())

    return cartela


def exibir_cartela(cartela, numeros_marcados):
    print("\n\t  B    I    N    G    O")
    print("\t-------------------------")
    for i in range(5):
        linha = []
        for coluna in COLUNAS:
            num = cartela[coluna][i]
            if num == "LIVRE":
                linha.append("LIVRE")
            elif num in numeros_marcados:
                linha.append(f"*{num:02d}*")
            else:
                linha.append(f" {num:02d} ")
        print("\t| " + " | ".join(linha) + " |")
    print("\t-------------------------")


def simular_jogada(cartela):
    global numeros_sorteados
    numeros_sorteados.clear()

    numeros_marcados = {"LIVRE"}
    numeros_a_marcar = {num for col in cartela.values() for num in col if isinstance(num, int)}

    print(" INÍCIO DA JOGADA ")
    exibir_cartela(cartela, numeros_marcados)

    while len(numeros_marcados) < 25:
        input("\nPressione ENTER para sortear a próxima bola... ")

        bola = sortear_bola()
        if bola is None:
            print("Todas as bolas foram sorteadas. Sem vencedor.")
            break

        print(f" Número sorteado: {bola}")

        if bola in numeros_a_marcar:
            numeros_marcados.add(bola)
            print(f" O número {bola} está na sua cartela!")

        exibir_cartela(cartela, numeros_marcados)

        if len(numeros_marcados) == 25:
            print(f"\n BINGO! Você venceu em {len(numeros_sorteados)} sorteios!")
            break

    print("\n FIM DA JOGADA ")
    print("Números sorteados:", sorted(list(numeros_sorteados)))


cartela = criar_cartela()
simular_jogada(cartela)
