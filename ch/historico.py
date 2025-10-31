# historico.py - Gerenciamento de histórico de consumo
import csv
import os
from datetime import datetime

ARQUIVO_HISTORICO = "historico_consumo.csv"
HEADERS_HISTORICO = ["data_operacao", "tipo", "nome", "quantidade", "observacao"]

def _ensure_historico_exists():
    """Cria o CSV de histórico com cabeçalho caso não exista."""
    if not os.path.exists(ARQUIVO_HISTORICO):
        with open(ARQUIVO_HISTORICO, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS_HISTORICO)

def registrar_historico(tipo, nome, quantidade, observacao=""):
    """
    Registra uma movimentação no histórico.
    
    Args:
        tipo: "CONSUMO", "ADICAO", "REMOCAO"
        nome: Nome do insumo
        quantidade: Quantidade movimentada
        observacao: Informação adicional (opcional)
    """
    _ensure_historico_exists()
    data_operacao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(ARQUIVO_HISTORICO, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([data_operacao, tipo, nome, quantidade, observacao])

def ler_historico():
    """
    Lê o histórico de movimentações.
    
    Returns:
        Lista de dicionários com as movimentações
    """
    _ensure_historico_exists()
    historico = []
    
    with open(ARQUIVO_HISTORICO, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row:
                continue
            try:
                quantidade = int(row.get("quantidade", 0))
            except ValueError:
                quantidade = 0
            
            historico.append({
                "data_operacao": row.get("data_operacao", ""),
                "tipo": row.get("tipo", ""),
                "nome": row.get("nome", ""),
                "quantidade": quantidade,
                "observacao": row.get("observacao", "")
            })
    
    return historico

def limpar_historico():
    """Remove todos os registros do histórico."""
    _ensure_historico_exists()
    with open(ARQUIVO_HISTORICO, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS_HISTORICO)
