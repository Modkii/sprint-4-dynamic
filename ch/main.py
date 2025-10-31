# main.py - Programa principal com menu interativo

import os
from fila import Fila
from pilha import Pilha
from busca import busca_sequencial, busca_binaria
from ordenacao import merge_sort, quick_sort
from relatorio import gerar_relatorio
from dataset_utils import read_dataset, adicionar_insumo, remover_insumo
from datetime import datetime
from programacao_dinamica import PlanejadorConsumo, gerar_relatorio_pd, verificar_alertas_vencimento
from historico import registrar_historico, ler_historico

def mostrar_menu():
    """
    Exibe o menu principal do sistema e retorna a opção escolhida pelo usuário.

    Returns:
        str: Opção escolhida pelo usuário.
    """
    print("===== MENU - CONTROLE DE INSUMOS =====")
    print("1. Mostrar histórico de consumo (Fila)")
    print("2. Mostrar últimos consumos (Pilha)")
    print("3. Buscar insumo")
    print("4. Ordenar insumos")
    print("5. Gerar relatório CSV")
    print("6. Adicionar insumo")
    print("7. Remover insumo")
    print("8. Registrar consumo de insumo")
    print("9. Simulação de Planejamento Ótimo (Programação Dinâmica)")
    print("0. Sair")
    return input("Escolha uma opção: ").strip()

def pausar():
    """
    Pausa a execução do programa até que o usuário pressione ENTER.
    Limpa a tela após a pausa.
    """
    input("\n👉 Pressione ENTER para voltar ao menu...")
    os.system("cls" if os.name == "nt" else "clear")

def main():
    """
    Função principal do programa.
    Executa o loop do menu e chama as funcionalidades conforme a opção escolhida.
    """
    # limpa tela no início
    os.system("cls" if os.name == "nt" else "clear")

    while True:
        opcao = mostrar_menu()

        if opcao == "1":
            historico = ler_historico()
            if not historico:
                print("\n⚠️ Nenhum histórico de consumo registrado!")
                print("💡 Dica: Use a opção 8 para registrar consumos.")
            else:
                fila = Fila()
                for item in historico:
                    fila.enfileirar(item)
                print(f"\n📌 Histórico de Consumo (Fila FIFO) - Total: {len(historico)} registros")
                print("=" * 90)
                print(f"{'Data/Hora':<20} | {'Tipo':<10} | {'Insumo':<25} | {'Qtd':>5} | {'Obs':<20}")
                print("-" * 90)
                for i in fila.mostrar():
                    emoji = "📤" if i['tipo'] == "CONSUMO" else "📥" if i['tipo'] == "ADICAO" else "🗑️"
                    print(f"{i['data_operacao']:<20} | {emoji} {i['tipo']:<8} | {i['nome']:<25} | {i['quantidade']:>5} | {i['observacao']:<20}")
            pausar()

        elif opcao == "2":
            historico = ler_historico()
            if not historico:
                print("\n⚠️ Nenhum histórico de consumo registrado!")
                print("💡 Dica: Use a opção 8 para registrar consumos.")
            else:
                pilha = Pilha()
                for item in historico:
                    pilha.empilhar(item)
                # Pilha inverte a ordem (LIFO)
                print(f"\n📌 Últimos Consumos (Pilha LIFO) - Total: {len(historico)} registros")
                print("=" * 90)
                print(f"{'Data/Hora':<20} | {'Tipo':<10} | {'Insumo':<25} | {'Qtd':>5} | {'Obs':<20}")
                print("-" * 90)
                # Mostra os últimos 20 registros (mais recentes)
                for i in reversed(pilha.mostrar()[-20:]):
                    emoji = "📤" if i['tipo'] == "CONSUMO" else "📥" if i['tipo'] == "ADICAO" else "🗑️"
                    print(f"{i['data_operacao']:<20} | {emoji} {i['tipo']:<8} | {i['nome']:<25} | {i['quantidade']:>5} | {i['observacao']:<20}")
            pausar()

        elif opcao == "3":
            insumos = read_dataset()
            if not insumos:
                print("\n⚠️ Nenhum insumo cadastrado!")
                pausar()
                continue
                
            nome = input("Digite o nome do insumo para buscar: ").strip()
            
            print("\n🔍 Busca Sequencial:")
            idx = busca_sequencial(insumos, nome)
            if idx != -1:
                item = insumos[idx]
                print(f"✅ Encontrado!")
                print(f"   Nome: {item['nome']}")
                print(f"   Quantidade: {item['quantidade']} unidades")
                print(f"   Validade: {item['validade']}")
                print(f"   Data de registro: {item['data']}")
            else:
                print("❌ Não encontrado!")

            print("\n🔍 Busca Binária (após ordenar por nome):")
            insumos_ordenados = merge_sort(insumos, chave="nome")
            idx = busca_binaria(insumos_ordenados, nome)
            if idx != -1:
                item = insumos_ordenados[idx]
                print(f"✅ Encontrado!")
                print(f"   Nome: {item['nome']}")
                print(f"   Quantidade: {item['quantidade']} unidades")
                print(f"   Validade: {item['validade']}")
                print(f"   Data de registro: {item['data']}")
            else:
                print("❌ Não encontrado!")
            pausar()

        elif opcao == "4":
            insumos = read_dataset()
            if not insumos:
                print("\n⚠️ Nenhum insumo cadastrado!")
                pausar()
                continue
                
            print("\n📊 Ordenação de Insumos")
            print("a) Por quantidade (Merge Sort)")
            print("b) Por validade (Quick Sort)")
            print("c) Por nome (Merge Sort)")
            escolha = input("Escolha (a/b/c): ").strip().lower()

            if escolha == "a":
                ordenados = merge_sort(insumos, chave="quantidade")
                criterio = "quantidade"
            elif escolha == "c":
                ordenados = merge_sort(insumos, chave="nome")
                criterio = "nome"
            else:
                ordenados = quick_sort(insumos, chave="validade")
                criterio = "validade"

            print(f"\n📌 Insumos ordenados por {criterio}:")
            print("-" * 80)
            for idx, item in enumerate(ordenados, 1):
                print(f"{idx:2}. {item['nome']:25} | Qtd: {item['quantidade']:4} | Validade: {item['validade']} | Data: {item['data']}")
            pausar()

        elif opcao == "5":
            insumos = read_dataset()
            if insumos:
                gerar_relatorio(insumos)
            else:
                print("⚠️ Dataset vazio. Nenhum relatório gerado.")
            pausar()

        elif opcao == "6":
            print("\n➕ Adicionar insumo")
            data = pedir_data()
            nome = input("Nome do insumo: ").strip()
            try:
                quantidade = int(input("Quantidade: ").strip())
                if quantidade <= 0:
                    print("❌ Quantidade deve ser maior que zero.")
                    pausar()
                    continue
            except ValueError:
                print("❌ Quantidade inválida. Use um número inteiro.")
                pausar()
                continue
            validade = pedir_data()
            adicionar_insumo(data, nome, quantidade, validade)
            registrar_historico("ADICAO", nome, quantidade, f"Validade: {validade}")
            print(f"✅ Insumo '{nome}' adicionado com sucesso!")
            pausar()

        elif opcao == "7":
            print("\n🗑️ Remover insumo")
            nome = input("Nome do insumo a remover: ").strip()
            print("1) Remover todas as ocorrências com esse nome")
            print("2) Remover apenas na data específica (nome + data)")
            modo = input("Escolha (1/2): ").strip()
            if modo == "2":
                data = input("Data (YYYY-MM-DD): ").strip()
                removidos = remover_insumo(nome, data=data)
            else:
                removidos = remover_insumo(nome)
            if removidos > 0:
                registrar_historico("REMOCAO", nome, removidos, "Remoção manual")
                print(f"🗑️ {removidos} registro(s) removido(s).")
            else:
                print("⚠️ Nenhum registro encontrado para remoção.")
            pausar()

        elif opcao == "8":
            insumos = read_dataset()
            if not insumos:
                print("⚠️ Nenhum insumo disponível para consumo.")
                pausar()
                continue

            print("\n📦 Insumos disponíveis:")
            print("-" * 80)
            nomes = sorted(set([i["nome"] for i in insumos]))
            for idx, nome in enumerate(nomes, 1):
                # Calcula total disponível deste insumo
                total = sum(i["quantidade"] for i in insumos if i["nome"] == nome)
                print(f"{idx:2}. {nome:30} - Estoque total: {total} unidades")

            escolha = input("\nEscolha o insumo pelo número: ").strip()
            try:
                idx = int(escolha) - 1
                if idx < 0 or idx >= len(nomes):
                    raise ValueError
            except ValueError:
                print("❌ Escolha inválida.")
                pausar()
                continue

            nome = nomes[idx]
            
            # Mostra todos os lotes deste insumo
            lotes_insumo = [i for i in insumos if i["nome"] == nome]
            print(f"\n📋 Lotes disponíveis de '{nome}':")
            print("-" * 80)
            for i, lote in enumerate(lotes_insumo, 1):
                print(f"   {i}. Data: {lote['data']} | Qtd: {lote['quantidade']} | Validade: {lote['validade']}")
            
            try:
                quantidade_consumida = int(input("\nQuantidade a consumir: ").strip())
                if quantidade_consumida <= 0:
                    print("❌ Quantidade deve ser maior que zero.")
                    pausar()
                    continue
            except ValueError:
                print("❌ Quantidade inválida.")
                pausar()
                continue

            # Calcula total disponível
            total_disponivel = sum(i["quantidade"] for i in lotes_insumo)
            
            if quantidade_consumida > total_disponivel:
                print(f"❌ Quantidade insuficiente! Disponível: {total_disponivel} unidades")
                pausar()
                continue
            
            # Consome usando FIFO (primeiro lote primeiro)
            lotes_insumo.sort(key=lambda x: x['validade'])  # Ordena por validade
            restante = quantidade_consumida
            lotes_consumidos = []
            
            for insumo in lotes_insumo:
                if restante <= 0:
                    break
                
                if insumo["quantidade"] >= restante:
                    insumo["quantidade"] -= restante
                    lotes_consumidos.append((insumo["data"], restante))
                    restante = 0
                    if insumo["quantidade"] == 0:
                        insumos.remove(insumo)
                else:
                    lotes_consumidos.append((insumo["data"], insumo["quantidade"]))
                    restante -= insumo["quantidade"]
                    insumo["quantidade"] = 0
                    insumos.remove(insumo)
            
            print(f"\n✅ Consumo de {quantidade_consumida} unidades de '{nome}' registrado!")
            print("\n📊 Detalhes do consumo (FIFO - por ordem de validade):")
            for data_lote, qtd in lotes_consumidos:
                print(f"   • {qtd} unidades do lote de {data_lote}")

            # Registra no histórico
            registrar_historico("CONSUMO", nome, quantidade_consumida, f"FIFO - {len(lotes_consumidos)} lote(s)")

            # Atualiza o CSV
            from dataset_utils import salvar_csv
            salvar_csv(insumos)

            pausar()

        elif opcao == "9":
            print("\n🔮 SIMULAÇÃO DE PLANEJAMENTO ÓTIMO - PROGRAMAÇÃO DINÂMICA")
            print("=" * 70)
            
            insumos = read_dataset()
            if not insumos:
                print("⚠️ Nenhum insumo disponível. Adicione insumos primeiro.")
                pausar()
                continue
            
            # Coleta parâmetros da simulação
            try:
                dias = int(input("Digite o número de dias para simular (ex: 30): ").strip())
                if dias <= 0:
                    print("❌ O número de dias deve ser positivo.")
                    pausar()
                    continue
            except ValueError:
                print("❌ Valor inválido. Use um número inteiro.")
                pausar()
                continue
            
            # Mostra insumos disponíveis
            nomes_unicos = sorted(set([i["nome"] for i in insumos]))
            print("\n📦 Insumos disponíveis:")
            for idx, nome in enumerate(nomes_unicos, 1):
                print(f"   {idx}. {nome}")
            
            # Coleta demanda diária para cada insumo
            print("\n📊 Digite a demanda diária esperada para cada insumo:")
            demanda_diaria = {}
            
            for nome in nomes_unicos:
                while True:
                    try:
                        qtd = input(f"   {nome} (unidades/dia): ").strip()
                        if qtd == "":
                            qtd = "0"
                        demanda_diaria[nome] = int(qtd)
                        if demanda_diaria[nome] < 0:
                            print("   ❌ A demanda não pode ser negativa.")
                            continue
                        break
                    except ValueError:
                        print("   ❌ Valor inválido. Use um número inteiro.")
            
            # Escolhe o método (recursivo ou iterativo)
            print("\n🔧 Escolha o método de resolução:")
            print("   a) Recursivo com Memoização")
            print("   b) Iterativo (Bottom-up)")
            metodo = input("Escolha (a/b): ").strip().lower()
            
            # Cria o planejador
            planejador = PlanejadorConsumo(insumos, dias, demanda_diaria)
            
            print("\n⏳ Processando planejamento ótimo...")
            
            try:
                if metodo == "a":
                    custo, plano = planejador.resolver_recursivo()
                    print("✅ Planejamento calculado usando método RECURSIVO com MEMOIZAÇÃO")
                else:
                    custo, plano = planejador.resolver_iterativo()
                    print("✅ Planejamento calculado usando método ITERATIVO (bottom-up)")
                
                print(f"\n💰 Custo total estimado: {custo:.2f}")
                
                # Gera relatório
                gerar_relatorio_pd(custo, plano)
                print("\n📄 Relatório detalhado salvo em: relatorio_pd.txt")
                
                # Verifica alertas
                alertas = verificar_alertas_vencimento(plano)
                if alertas:
                    print(f"\n⚠️  ALERTAS IMPORTANTES ({len(alertas)} alertas):")
                    for alerta in alertas[:10]:  # Mostra até 10 alertas
                        print(f"   {alerta['mensagem']} (Dia {alerta['dia']})")
                    if len(alertas) > 10:
                        print(f"   ... e mais {len(alertas) - 10} alertas (veja o relatório completo)")
                
                # Resumo rápido
                print("\n📊 RESUMO DO PLANEJAMENTO:")
                total_vencimentos = sum(sum(acao['vencimentos'].values()) for acao in plano)
                total_rupturas = sum(sum(acao['rupturas'].values()) for acao in plano)
                total_reposicoes = sum(sum(acao['reposicoes'].values()) for acao in plano)
                
                print(f"   • Período simulado: {dias} dias")
                print(f"   • Total de unidades vencidas: {total_vencimentos}")
                print(f"   • Total de rupturas de estoque: {total_rupturas}")
                print(f"   • Total de reposições necessárias: {total_reposicoes}")
                
                if total_vencimentos > 0:
                    print("\n   💡 RECOMENDAÇÃO: Ajuste os estoques para reduzir desperdícios!")
                if total_rupturas > 0:
                    print("\n   💡 RECOMENDAÇÃO: Aumente a frequência de reposição!")
                
            except Exception as e:
                print(f"❌ Erro ao calcular planejamento: {e}")
            
            pausar()

        elif opcao == "0":
            print("👋 Saindo do programa...")
            break

        else:
            print("❌ Opção inválida, tente novamente.")
            pausar()

def pedir_data():
    """
    Solicita ao usuário uma data no formato YYYY-MM-DD e valida o formato.

    Returns:
        str: Data válida no formato YYYY-MM-DD.
    """
    while True:
        data = input("Data (YYYY-MM-DD): ").strip()
        try:
            # tenta converter para datetime
            datetime.strptime(data, "%Y-%m-%d")
            return data
        except ValueError:
            print("❌ Data inválida! Use o formato correto: YYYY-MM-DD")

if __name__ == "__main__":
    main()





