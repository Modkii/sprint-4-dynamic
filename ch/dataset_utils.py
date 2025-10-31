# dataset_utils.py
import csv
import os
import json

ARQUIVO = "insumos.csv"
HEADERS = ["data", "nome", "quantidade", "validade"]

def _ensure_file_exists():
    """Cria o CSV com cabeçalho caso não exista."""
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

def read_dataset():
    """
    Lê o CSV e retorna uma lista de dicionários:
    [{ "data": "...", "nome": "...", "quantidade": int, "validade": "..." }, ...]
    """
    _ensure_file_exists()
    dados = []
    with open(ARQUIVO, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row:
                continue
            # normaliza e converte quantidade para inteiro
            quantidade_raw = row.get("quantidade", "") or "0"
            try:
                quantidade = int(quantidade_raw)
            except ValueError:
                quantidade = 0
            dados.append({
                "data": row.get("data", ""),
                "nome": row.get("nome", ""),
                "quantidade": quantidade,
                "validade": row.get("validade", "")
            })
    return dados

def adicionar_insumo(data, nome, quantidade, validade):
    """Adiciona uma linha no CSV (append)."""
    _ensure_file_exists()
    with open(ARQUIVO, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([data, nome, str(quantidade), validade])

def remover_insumo(nome, data=None):
    """
    Remove registros do CSV.
    - Se data for None: remove todas ocorrências com esse nome.
    - Se data informado: remove apenas registros com nome + data.
    Retorna a quantidade de registros removidos.
    """
    _ensure_file_exists()
    rows_keep = []
    removed = 0
    with open(ARQUIVO, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row_nome = row.get("nome", "")
            row_data = row.get("data", "")
            if row_nome == nome and (data is None or row_data == data):
                removed += 1
                continue
            rows_keep.append(row)

    # reescreve o arquivo com os registros restantes
    with open(ARQUIVO, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        for r in rows_keep:
            writer.writerow({
                "data": r.get("data", ""),
                "nome": r.get("nome", ""),
                "quantidade": r.get("quantidade", ""),
                "validade": r.get("validade", "")
            })
    return removed

def salvar_dataset(insumos):
    with open("dataset.json", "w", encoding="utf-8") as f:
        json.dump(insumos, f, ensure_ascii=False, indent=2)

def salvar_csv(insumos):
    """Sobrescreve o CSV com a lista atualizada de insumos."""
    _ensure_file_exists()
    with open(ARQUIVO, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        for insumo in insumos:
            writer.writerow({
                "data": insumo.get("data", ""),
                "nome": insumo.get("nome", ""),
                "quantidade": insumo.get("quantidade", ""),
                "validade": insumo.get("validade", "")
            })
