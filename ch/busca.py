

def busca_sequencial(lista, alvo):
    """Busca sequencial: percorre a lista até encontrar o alvo"""
    for i, item in enumerate(lista):
        if item["nome"] == alvo:
            return i
    return -1

def busca_binaria(lista, alvo):
    """Busca binária: requer lista ordenada"""
    inicio, fim = 0, len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio]["nome"] == alvo:
            return meio
        elif lista[meio]["nome"] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1
