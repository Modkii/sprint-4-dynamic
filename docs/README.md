# 🏥 Sprint-4-DASA | Sistema de Controle de Insumos Hospitalares

Sistema em Python para gestão inteligente de insumos médico-hospitalares com **estruturas de dados** (Fila, Pilha), **algoritmos eficientes** (busca e ordenação), e **Programação Dinâmica** para planejamento ótimo de consumo e reposição.

---

## 🚀 Como Executar

```bash
cd ch
python main.py
```

---

## 📋 Funcionalidades do Sistema

### **Menu Principal - 9 Opções:**

1. **Histórico de Consumo (Fila FIFO)** - Visualiza operações em ordem cronológica
2. **Últimos Consumos (Pilha LIFO)** - Mostra operações mais recentes primeiro
3. **Buscar Insumo** - Busca sequencial ou binária por nome
4. **Ordenar Insumos** - Por quantidade, validade ou nome (Merge/Quick Sort)
5. **Gerar Relatório CSV** - Exporta dados formatados dos insumos
6. **Adicionar Insumo** - Cadastra novo item com data de validade
7. **Remover Insumo** - Remove itens do estoque
8. **Registrar Consumo** - Consome automaticamente pelo FIFO (validade mais próxima)
9. **Planejamento Ótimo (PD)** - Simula cenários futuros com otimização

---

## 💡 Como o Sistema Funciona?

1. **Persistência Automática:** Todas as operações são salvas em `insumos.csv` e `historico_consumo.csv`
2. **Rastreabilidade Total:** Cada adição, consumo ou remoção é registrada com timestamp
3. **Consumo Inteligente:** Sistema prioriza automaticamente itens com validade mais próxima (FIFO)
4. **Otimização de Estoque:** Programação Dinâmica calcula o plano ideal para minimizar desperdícios e rupturas
5. **Visualizações Múltiplas:** Estruturas de dados (Fila/Pilha) mostram o histórico de diferentes perspectivas
6. **Cache Inteligente (Memoization):** Leituras repetidas do CSV são até 50x mais rápidas com cache em memória

---

## 📁 Estrutura do Projeto

```
Pythonch/
├── ch/                              # Código-fonte principal
│   ├── main.py                      # Menu interativo e ponto de entrada
│   ├── fila.py                      # Estrutura de dados Fila (FIFO)
│   ├── pilha.py                     # Estrutura de dados Pilha (LIFO)
│   ├── busca.py                     # Busca sequencial e binária
│   ├── ordenacao.py                 # Merge Sort e Quick Sort
│   ├── dataset_utils.py             # Gerenciamento de dados CSV
│   ├── historico.py                 # Sistema de rastreamento de operações
│   ├── programacao_dinamica.py      # Algoritmos de PD (recursivo/iterativo)
│   ├── relatorio.py                 # Geração de relatórios
│   ├── insumos.csv                  # Base de dados dos insumos (gerado)
│   └── historico_consumo.csv        # Log de todas operações (gerado)
│
├── docs/                            # Documentação
│   ├── README.md                    # Documentação geral do projeto
│   └── Relatório.md                 # Relatório técnico acadêmico
│
├── README.md                        # Este arquivo
└── .gitignore                       # Configuração Git
```

---

## 🎓 Conceitos Implementados

- ✅ **Estruturas de Dados:** Fila (FIFO) e Pilha (LIFO)
- ✅ **Algoritmos de Busca:** Sequencial O(n) e Binária O(log n)
- ✅ **Algoritmos de Ordenação:** Merge Sort e Quick Sort O(n log n)
- ✅ **Programação Dinâmica:** Versões recursiva (memoização) e iterativa (bottom-up)
- ✅ **Memoization:** Cache em memória para otimização de leituras CSV (30-50x mais rápido)
- ✅ **Persistência de Dados:** CSV com leitura/escrita otimizada
- ✅ **Sistema de Histórico:** Rastreabilidade completa de operações

---

## 🧪 Exemplo de Uso

### Cadastrar Insumo
```
Opção 6: Adicionar Insumo
Nome: Paracetamol
Quantidade: 100
Validade: 2026-03-01
```

### Consultar Histórico (Fila)
```
Opção 1: Mostrar Histórico de Consumo (Fila)
Exibe em ordem cronológica todas as operações
```

### Simular Planejamento Ótimo
```
Opção 9: Planejamento Ótimo (PD)
Período: 30 dias
Demanda diária: 5 unidades por insumo
Resultado: Custo total otimizado e recomendações de reposição
```

---

## 📚 Documentação Técnica

Consulte `docs/Relatório.md` para explicações detalhadas de:
- Como cada estrutura de dados é aplicada no contexto hospitalar
- Complexidade algorítmica de cada operação
- Modelagem da Programação Dinâmica
- Exemplos práticos de uso

---

## 🛠️ Requisitos

- **Python 3.x** (testado em 3.8+)
- **Bibliotecas:** Apenas padrão do Python (csv, os, datetime, json, typing)
- **Sistema Operacional:** Windows, Linux ou macOS

---

## 👥 Integrantes

- **Gabriel Matis Simões** - RM556171
- **Vitor Alves Titus Eskes** - RM555137
- **Nathan Craveiro Gonçalves Amin** - RM555508

---

## 📜 Licença

Este projeto é de uso acadêmico para o **Sprint 4 - DASA**.

---

**Sprint-4-DASA** | Estruturas de Dados e Algoritmos aplicados à Saúde 🏥



