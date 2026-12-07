estoque = 0.0


def adicionar_litros(quantidade):
    global estoque
    estoque += quantidade


def remover_litros(quantidade):
    global estoque
    if quantidade > estoque:
        print("Erro: quantidade maior que o estoque")
        return
    estoque -= quantidade


adicionar_litros(10.0)
remover_litros(3.0)
print(f"Estoque atual: {estoque} L")