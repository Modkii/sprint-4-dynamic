

class Fila:
    def __init__(self):
        self.itens = []

    def enfileirar(self, item):
        """Adiciona um item ao final da fila"""
        self.itens.append(item)

    def desenfileirar(self):
        """Remove o primeiro item da fila"""
        if not self.esta_vazia():
            return self.itens.pop(0)
        return None

    def esta_vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)

    def mostrar(self):
        """Mostra todos os itens da fila"""
        return self.itens
