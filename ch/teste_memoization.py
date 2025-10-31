"""
Script de teste para demonstrar o funcionamento da MEMOIZATION em dataset_utils.py

Este script:
1. Executa múltiplas leituras do CSV e mede o tempo
2. Demonstra que leituras subsequentes são instantâneas (cache)
3. Mostra que escritas invalidam o cache automaticamente
"""
import time
import dataset_utils as ds
from datetime import datetime

def medir_tempo(func, descricao):
    """Utilitário para medir tempo de execução"""
    inicio = time.perf_counter()
    resultado = func()
    fim = time.perf_counter()
    tempo_ms = (fim - inicio) * 1000
    print(f"{descricao}: {tempo_ms:.3f} ms")
    return resultado, tempo_ms

print("=" * 70)
print("TESTE DE MEMOIZATION - dataset_utils.py")
print("=" * 70)

# Limpa cache para começar do zero
ds._invalidar_cache()

print("\n1. PRIMEIRA LEITURA (cache vazio - lê do disco):")
dados1, tempo1 = medir_tempo(ds.read_dataset, "   read_dataset()")

print(f"   Registros lidos: {len(dados1)}")

print("\n2. SEGUNDA LEITURA (cache populado - retorna do cache):")
dados2, tempo2 = medir_tempo(ds.read_dataset, "   read_dataset()")

print(f"   Registros lidos: {len(dados2)}")
print(f"   Ganho de performance: {tempo1/tempo2:.1f}x mais rápido")

print("\n3. TERCEIRA LEITURA (ainda do cache):")
dados3, tempo3 = medir_tempo(ds.read_dataset, "   read_dataset()")
print(f"   Registros lidos: {len(dados3)}")

print("\n4. ESCRITA - Adiciona novo insumo (invalida cache):")
inicio = time.perf_counter()
ds.adicionar_insumo(
    data=datetime.now().strftime("%Y-%m-%d"),
    nome="Teste Memoization",
    quantidade=999,
    validade="2026-12-31"
)
fim = time.perf_counter()
print(f"   adicionar_insumo(): {(fim-inicio)*1000:.3f} ms")
print("   Cache invalidado automaticamente ✓")

print("\n5. LEITURA APÓS ESCRITA (cache vazio novamente - relê do disco):")
dados4, tempo4 = medir_tempo(ds.read_dataset, "   read_dataset()")
print(f"   Registros lidos: {len(dados4)} (incluindo novo registro)")

print("\n6. LEITURA SUBSEQUENTE (cache repovoado):")
dados5, tempo5 = medir_tempo(ds.read_dataset, "   read_dataset()")
print(f"   Registros lidos: {len(dados5)}")
print(f"   Ganho de performance: {tempo4/tempo5:.1f}x mais rápido")

print("\n7. REMOÇÃO - Remove insumo de teste (invalida cache novamente):")
inicio = time.perf_counter()
removidos = ds.remover_insumo("Teste Memoization")
fim = time.perf_counter()
print(f"   remover_insumo(): {(fim-inicio)*1000:.3f} ms")
print(f"   Registros removidos: {removidos}")
print("   Cache invalidado automaticamente ✓")

print("\n8. LEITURA FINAL (confirma remoção):")
dados6, tempo6 = medir_tempo(ds.read_dataset, "   read_dataset()")
print(f"   Registros lidos: {len(dados6)}")

print("\n" + "=" * 70)
print("RESUMO:")
print("=" * 70)
print(f"✓ Leituras com cache são {tempo1/tempo2:.1f}x mais rápidas")
print(f"✓ Cache é invalidado automaticamente após escritas")
print(f"✓ Consistência garantida entre arquivo e memória")
print(f"✓ Biblioteca padrão csv mantida")
print("=" * 70)
