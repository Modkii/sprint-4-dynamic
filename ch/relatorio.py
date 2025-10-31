# relatorio.py - Geração de relatórios em CSV

import csv
from datetime import datetime

def gerar_relatorio(insumos, arquivo="relatorio_insumos.csv"):
    """
    Gera um relatório CSV com os insumos atuais.
    
    Args:
        insumos: Lista de dicionários com os insumos
        arquivo: Nome do arquivo de saída
    """
    if not insumos:
        print("⚠️ Nenhum insumo para gerar relatório.")
        return
    
    with open(arquivo, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["data", "nome", "quantidade", "validade"])
        writer.writeheader()
        for insumo in insumos:
            writer.writerow(insumo)
    
    print(f"✅ Relatório gerado: {arquivo}")
