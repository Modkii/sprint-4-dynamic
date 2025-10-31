# dataset_utils.py
"""
Módulo de gerenciamento de dados CSV com MEMOIZATION.

REFATORAÇÃO APLICADA:
=====================
Este módulo foi refatorado para implementar memoization (cache em memória)
com o objetivo de otimizar operações de leitura do arquivo CSV.

MECANISMO DE CACHE:
-------------------
1. Cache Global (_CACHE_CSV):
   - Dicionário que armazena dados lidos do CSV em memória
   - Chave: nome do arquivo (ARQUIVO)
   - Valor: lista de dicionários com os dados

2. Leitura (read_dataset):
   - ANTES: Sempre lia o arquivo CSV do disco (I/O toda vez)
   - DEPOIS: Verifica cache primeiro; só lê do disco se cache vazio
   - BENEFÍCIO: Reduz drasticamente operações de I/O em leituras repetidas

3. Escrita (adicionar_insumo, remover_insumo, salvar_csv):
   - ANTES: Escrevia no arquivo sem considerar cache
   - DEPOIS: Após escrever, invalida o cache (_invalidar_cache)
   - BENEFÍCIO: Mantém consistência entre arquivo e cache

CONSISTÊNCIA:
-------------
- Toda operação de escrita invalida o cache automaticamente
- Próxima leitura recarrega dados atualizados do arquivo
- Garante que dados em memória sempre refletem o estado do arquivo

PERFORMANCE:
------------
- 1ª leitura: O(n) - lê do disco
- Leituras subsequentes: O(1) - retorna do cache (sem I/O)
- Escritas: O(n) + invalidação O(1)
"""
import csv
import os
import json

ARQUIVO = "insumos.csv"
HEADERS = ["data", "nome", "quantidade", "validade"]

# ============================================================================
# MEMOIZATION: Cache global para dados do CSV
# ============================================================================
# Dicionário que armazena dados lidos do CSV em memória
# Chave: nome do arquivo (ARQUIVO), Valor: lista de dicionários (dados)
_CACHE_CSV = {}

def _invalidar_cache():
    """
    Invalida (limpa) o cache global de dados CSV.
    Deve ser chamada sempre que o arquivo CSV for modificado (escrita).
    """
    global _CACHE_CSV
    _CACHE_CSV.clear()

def _obter_cache():
    """
    Retorna os dados cacheados do arquivo CSV se disponíveis.
    Retorna None se o cache estiver vazio (dados ainda não foram lidos).
    """
    return _CACHE_CSV.get(ARQUIVO)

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
    
    REFATORAÇÃO COM MEMOIZATION:
    - Primeiro verifica se os dados já estão no cache (_CACHE_CSV)
    - Se sim, retorna imediatamente os dados cacheados (evita I/O)
    - Se não, lê do arquivo CSV, armazena no cache e retorna
    - Isso otimiza leituras repetidas do mesmo arquivo
    """
    _ensure_file_exists()
    
    # MEMOIZATION: Verifica se dados já estão em cache
    dados_cache = _obter_cache()
    if dados_cache is not None:
        # Retorna cópia para evitar modificações externas no cache
        return list(dados_cache)
    
    # Cache vazio: lê do arquivo CSV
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
    
    # MEMOIZATION: Armazena dados lidos no cache para reutilização
    _CACHE_CSV[ARQUIVO] = list(dados)
    
    return dados

def adicionar_insumo(data, nome, quantidade, validade):
    """
    Adiciona uma linha no CSV (append).
    
    REFATORAÇÃO COM MEMOIZATION:
    - Após escrever no arquivo, invalida o cache para forçar releitura
    - Isso garante que a próxima chamada a read_dataset() terá dados atualizados
    """
    _ensure_file_exists()
    with open(ARQUIVO, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([data, nome, str(quantidade), validade])
    
    # MEMOIZATION: Invalida cache após escrita para manter consistência
    _invalidar_cache()

def remover_insumo(nome, data=None):
    """
    Remove registros do CSV.
    - Se data for None: remove todas ocorrências com esse nome.
    - Se data informado: remove apenas registros com nome + data.
    Retorna a quantidade de registros removidos.
    
    REFATORAÇÃO COM MEMOIZATION:
    - Após reescrever o arquivo, invalida o cache
    - Garante que próximas leituras refletem as remoções realizadas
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
    
    # MEMOIZATION: Invalida cache após modificação do arquivo
    _invalidar_cache()
    
    return removed

def salvar_dataset(insumos):
    with open("dataset.json", "w", encoding="utf-8") as f:
        json.dump(insumos, f, ensure_ascii=False, indent=2)

def salvar_csv(insumos):
    """
    Sobrescreve o CSV com a lista atualizada de insumos.
    
    REFATORAÇÃO COM MEMOIZATION:
    - Após sobrescrever o arquivo, invalida o cache
    - Garante consistência entre arquivo e cache em memória
    """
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
    
    # MEMOIZATION: Invalida cache após sobrescrever arquivo
    _invalidar_cache()
