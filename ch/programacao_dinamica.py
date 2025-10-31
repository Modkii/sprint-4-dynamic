# programacao_dinamica.py - Algoritmos de Programação Dinâmica para Planejamento de Consumo

from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import json

class PlanejadorConsumo:
    """
    Classe que implementa Programação Dinâmica para planejamento ótimo
    de consumo e reposição de insumos médico-hospitalares.
    
    Estados: (dia, estoque_insumo1, estoque_insumo2, ..., estoque_insumoN)
    Decisões: quantidade a consumir/repor de cada insumo em cada dia
    Transição: estoque_novo = estoque_atual - consumo + reposição
    Objetivo: minimizar desperdício por vencimento + penalidade por ruptura
    """
    
    def __init__(self, insumos: List[Dict], dias_simulacao: int, demanda_diaria: Dict[str, int]):
        """
        Inicializa o planejador.
        
        Args:
            insumos: Lista de dicionários com dados dos insumos (do CSV)
            dias_simulacao: Número de dias para simular
            demanda_diaria: Dicionário {nome_insumo: quantidade_necessária_por_dia}
        """
        self.insumos = insumos
        self.dias_simulacao = dias_simulacao
        self.demanda_diaria = demanda_diaria
        self.data_inicio = datetime.now()
        
        # Agrupa insumos por nome e calcula estoque total
        self.estoque_por_nome = {}
        self.validades_por_nome = {}
        
        for insumo in insumos:
            nome = insumo['nome']
            if nome not in self.estoque_por_nome:
                self.estoque_por_nome[nome] = 0
                self.validades_por_nome[nome] = []
            
            self.estoque_por_nome[nome] += insumo['quantidade']
            self.validades_por_nome[nome].append({
                'quantidade': insumo['quantidade'],
                'validade': insumo['validade']
            })
        
        # Ordena por validade (FIFO - primeiro a vencer, primeiro a sair)
        for nome in self.validades_por_nome:
            self.validades_por_nome[nome].sort(key=lambda x: x['validade'])
        
        # Memoização para versão recursiva
        self.memo = {}
        
        # Custos de penalidade
        self.CUSTO_DESPERDICIO = 10  # Custo por unidade desperdiçada
        self.CUSTO_RUPTURA = 50      # Custo por unidade em falta
        self.CUSTO_REPOSICAO = 5     # Custo por unidade reposta
    
    def _criar_estado(self, dia: int, estoques: Dict[str, int]) -> Tuple:
        """
        Cria uma tupla representando o estado atual.
        
        Args:
            dia: Dia atual da simulação
            estoques: Dicionário {nome_insumo: quantidade_em_estoque}
        
        Returns:
            Tupla representando o estado (imutável para usar como chave)
        """
        itens = [dia] + [estoques.get(nome, 0) for nome in sorted(self.estoque_por_nome.keys())]
        return tuple(itens)
    
    def _calcular_custo(self, desperdicios: Dict[str, int], rupturas: Dict[str, int], 
                        reposicoes: Dict[str, int]) -> float:
        """
        Calcula o custo total baseado em desperdícios, rupturas e reposições.
        
        Args:
            desperdicios: Dicionário {nome_insumo: quantidade_desperdiçada}
            rupturas: Dicionário {nome_insumo: quantidade_em_falta}
            reposicoes: Dicionário {nome_insumo: quantidade_reposta}
        
        Returns:
            Custo total
        """
        custo = 0
        
        for nome, qtd in desperdicios.items():
            custo += qtd * self.CUSTO_DESPERDICIO
        
        for nome, qtd in rupturas.items():
            custo += qtd * self.CUSTO_RUPTURA
        
        for nome, qtd in reposicoes.items():
            custo += qtd * self.CUSTO_REPOSICAO
        
        return custo
    
    def _verificar_vencimentos(self, dia: int, estoques_detalhados: Dict) -> Dict[str, int]:
        """
        Verifica quais insumos venceram no dia atual.
        
        Args:
            dia: Dia atual da simulação
            estoques_detalhados: Estrutura detalhada de estoque com validades
        
        Returns:
            Dicionário {nome_insumo: quantidade_vencida}
        """
        data_atual = self.data_inicio + timedelta(days=dia)
        vencimentos = {}
        
        for nome, lotes in estoques_detalhados.items():
            qtd_vencida = 0
            for lote in lotes:
                validade = datetime.strptime(lote['validade'], "%Y-%m-%d")
                if validade < data_atual and lote['quantidade'] > 0:
                    qtd_vencida += lote['quantidade']
            
            if qtd_vencida > 0:
                vencimentos[nome] = qtd_vencida
        
        return vencimentos
    
    def resolver_recursivo(self, dia: int = 0, estoques: Optional[Dict[str, int]] = None,
                          estoques_detalhados: Optional[Dict] = None) -> Tuple[float, List[Dict]]:
        """
        Versão RECURSIVA com MEMOIZAÇÃO do algoritmo de Programação Dinâmica.
        
        Args:
            dia: Dia atual da simulação (0 = primeiro dia)
            estoques: Dicionário com estoque atual de cada insumo
            estoques_detalhados: Estrutura detalhada com validades
        
        Returns:
            Tupla (custo_mínimo, plano_de_ações)
        """
        # Inicialização no primeiro dia
        if estoques is None:
            estoques = self.estoque_por_nome.copy()
        
        if estoques_detalhados is None:
            estoques_detalhados = {}
            for nome in self.validades_por_nome:
                estoques_detalhados[nome] = [lote.copy() for lote in self.validades_por_nome[nome]]
        
        # Caso base: fim da simulação
        if dia >= self.dias_simulacao:
            return 0, []
        
        # Verifica memoização
        estado = self._criar_estado(dia, estoques)
        if estado in self.memo:
            return self.memo[estado]
        
        # Verifica vencimentos
        vencimentos = self._verificar_vencimentos(dia, estoques_detalhados)
        
        # Remove itens vencidos do estoque
        novos_estoques_detalhados = {}
        for nome, lotes in estoques_detalhados.items():
            novos_estoques_detalhados[nome] = []
            for lote in lotes:
                data_validade = datetime.strptime(lote['validade'], "%Y-%m-%d")
                data_atual = self.data_inicio + timedelta(days=dia)
                if data_validade >= data_atual:
                    novos_estoques_detalhados[nome].append(lote.copy())
        
        # Atualiza estoques após vencimentos
        estoques_atualizados = {}
        for nome in estoques:
            total = sum(lote['quantidade'] for lote in novos_estoques_detalhados.get(nome, []))
            estoques_atualizados[nome] = total
        
        # Processa demanda do dia
        consumos = {}
        rupturas = {}
        
        for nome, demanda in self.demanda_diaria.items():
            estoque_disponivel = estoques_atualizados.get(nome, 0)
            
            if estoque_disponivel >= demanda:
                # Consome seguindo FIFO
                consumos[nome] = demanda
                restante = demanda
                
                for lote in novos_estoques_detalhados.get(nome, []):
                    if restante <= 0:
                        break
                    
                    if lote['quantidade'] >= restante:
                        lote['quantidade'] -= restante
                        restante = 0
                    else:
                        restante -= lote['quantidade']
                        lote['quantidade'] = 0
                
                estoques_atualizados[nome] -= demanda
            else:
                # Ruptura de estoque
                consumos[nome] = estoque_disponivel
                rupturas[nome] = demanda - estoque_disponivel
                estoques_atualizados[nome] = 0
                
                # Zera todos os lotes
                for lote in novos_estoques_detalhados.get(nome, []):
                    lote['quantidade'] = 0
        
        # Decisão de reposição (estratégia: repor quando estoque < 2x demanda)
        reposicoes = {}
        for nome, demanda in self.demanda_diaria.items():
            estoque_atual = estoques_atualizados.get(nome, 0)
            if estoque_atual < 2 * demanda:
                # Repõe para 5 dias de demanda
                qtd_repor = max(0, 5 * demanda - estoque_atual)
                reposicoes[nome] = qtd_repor
                estoques_atualizados[nome] += qtd_repor
                
                # Adiciona novo lote com validade futura (6 meses)
                nova_validade = (self.data_inicio + timedelta(days=dia+180)).strftime("%Y-%m-%d")
                if nome not in novos_estoques_detalhados:
                    novos_estoques_detalhados[nome] = []
                novos_estoques_detalhados[nome].append({
                    'quantidade': qtd_repor,
                    'validade': nova_validade
                })
        
        # Calcula custo do dia atual
        custo_dia = self._calcular_custo(vencimentos, rupturas, reposicoes)
        
        # Chamada recursiva para próximo dia
        custo_futuro, plano_futuro = self.resolver_recursivo(
            dia + 1, 
            estoques_atualizados, 
            novos_estoques_detalhados
        )
        
        # Custo total
        custo_total = custo_dia + custo_futuro
        
        # Constrói ação do dia
        acao = {
            'dia': dia,
            'data': (self.data_inicio + timedelta(days=dia)).strftime("%Y-%m-%d"),
            'vencimentos': vencimentos,
            'consumos': consumos,
            'rupturas': rupturas,
            'reposicoes': reposicoes,
            'custo': custo_dia,
            'estoques_finais': estoques_atualizados.copy()
        }
        
        plano_completo = [acao] + plano_futuro
        
        # Memoiza e retorna
        self.memo[estado] = (custo_total, plano_completo)
        return custo_total, plano_completo
    
    def resolver_iterativo(self) -> Tuple[float, List[Dict]]:
        """
        Versão ITERATIVA (bottom-up) do algoritmo de Programação Dinâmica.
        
        Returns:
            Tupla (custo_total, plano_de_ações)
        """
        plano = []
        custo_total = 0
        
        # Inicializa estoques
        estoques = self.estoque_por_nome.copy()
        estoques_detalhados = {}
        for nome in self.validades_por_nome:
            estoques_detalhados[nome] = [lote.copy() for lote in self.validades_por_nome[nome]]
        
        # Itera por cada dia (bottom-up)
        for dia in range(self.dias_simulacao):
            data_atual = self.data_inicio + timedelta(days=dia)
            
            # Verifica vencimentos
            vencimentos = {}
            for nome, lotes in estoques_detalhados.items():
                qtd_vencida = 0
                lotes_validos = []
                
                for lote in lotes:
                    validade = datetime.strptime(lote['validade'], "%Y-%m-%d")
                    if validade < data_atual:
                        qtd_vencida += lote['quantidade']
                    else:
                        lotes_validos.append(lote)
                
                estoques_detalhados[nome] = lotes_validos
                if qtd_vencida > 0:
                    vencimentos[nome] = qtd_vencida
                    estoques[nome] = max(0, estoques[nome] - qtd_vencida)
            
            # Processa demanda
            consumos = {}
            rupturas = {}
            
            for nome, demanda in self.demanda_diaria.items():
                estoque_disponivel = estoques.get(nome, 0)
                
                if estoque_disponivel >= demanda:
                    consumos[nome] = demanda
                    restante = demanda
                    
                    # Consome FIFO
                    for lote in estoques_detalhados.get(nome, []):
                        if restante <= 0:
                            break
                        
                        if lote['quantidade'] >= restante:
                            lote['quantidade'] -= restante
                            restante = 0
                        else:
                            restante -= lote['quantidade']
                            lote['quantidade'] = 0
                    
                    estoques[nome] -= demanda
                else:
                    consumos[nome] = estoque_disponivel
                    rupturas[nome] = demanda - estoque_disponivel
                    estoques[nome] = 0
                    
                    for lote in estoques_detalhados.get(nome, []):
                        lote['quantidade'] = 0
            
            # Decisão de reposição
            reposicoes = {}
            for nome, demanda in self.demanda_diaria.items():
                estoque_atual = estoques.get(nome, 0)
                if estoque_atual < 2 * demanda:
                    qtd_repor = max(0, 5 * demanda - estoque_atual)
                    reposicoes[nome] = qtd_repor
                    estoques[nome] += qtd_repor
                    
                    nova_validade = (data_atual + timedelta(days=180)).strftime("%Y-%m-%d")
                    if nome not in estoques_detalhados:
                        estoques_detalhados[nome] = []
                    estoques_detalhados[nome].append({
                        'quantidade': qtd_repor,
                        'validade': nova_validade
                    })
            
            # Calcula custo do dia
            custo_dia = self._calcular_custo(vencimentos, rupturas, reposicoes)
            custo_total += custo_dia
            
            # Registra ação
            acao = {
                'dia': dia,
                'data': data_atual.strftime("%Y-%m-%d"),
                'vencimentos': vencimentos,
                'consumos': consumos,
                'rupturas': rupturas,
                'reposicoes': reposicoes,
                'custo': custo_dia,
                'estoques_finais': estoques.copy()
            }
            plano.append(acao)
        
        return custo_total, plano


def gerar_relatorio_pd(custo: float, plano: List[Dict], arquivo: str = "relatorio_pd.txt"):
    """
    Gera relatório detalhado do planejamento de consumo.
    
    Args:
        custo: Custo total do plano
        plano: Lista de ações diárias
        arquivo: Nome do arquivo de saída
    """
    with open(arquivo, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("RELATÓRIO DE PLANEJAMENTO ÓTIMO DE CONSUMO - PROGRAMAÇÃO DINÂMICA\n")
        f.write("=" * 80 + "\n\n")
        
        f.write(f"📊 CUSTO TOTAL DO PLANO: {custo:.2f}\n")
        f.write(f"📅 PERÍODO: {len(plano)} dias\n\n")
        
        # Resumo geral
        total_vencimentos = sum(sum(acao['vencimentos'].values()) for acao in plano)
        total_rupturas = sum(sum(acao['rupturas'].values()) for acao in plano)
        total_reposicoes = sum(sum(acao['reposicoes'].values()) for acao in plano)
        
        f.write("📈 RESUMO GERAL:\n")
        f.write(f"   • Total de unidades vencidas: {total_vencimentos}\n")
        f.write(f"   • Total de rupturas: {total_rupturas}\n")
        f.write(f"   • Total de reposições: {total_reposicoes}\n\n")
        
        # Detalhamento diário
        f.write("=" * 80 + "\n")
        f.write("DETALHAMENTO DIÁRIO\n")
        f.write("=" * 80 + "\n\n")
        
        for acao in plano:
            f.write(f"📅 DIA {acao['dia']} ({acao['data']}) - Custo: {acao['custo']:.2f}\n")
            f.write("-" * 80 + "\n")
            
            if acao['vencimentos']:
                f.write("   ⚠️  VENCIMENTOS:\n")
                for nome, qtd in acao['vencimentos'].items():
                    f.write(f"      • {nome}: {qtd} unidades desperdiçadas\n")
            
            if acao['consumos']:
                f.write("   ✅ CONSUMOS:\n")
                for nome, qtd in acao['consumos'].items():
                    f.write(f"      • {nome}: {qtd} unidades consumidas\n")
            
            if acao['rupturas']:
                f.write("   ❌ RUPTURAS (FALTA):\n")
                for nome, qtd in acao['rupturas'].items():
                    f.write(f"      • {nome}: {qtd} unidades em falta\n")
            
            if acao['reposicoes']:
                f.write("   📦 REPOSIÇÕES:\n")
                for nome, qtd in acao['reposicoes'].items():
                    f.write(f"      • {nome}: {qtd} unidades repostas\n")
            
            f.write("   📊 ESTOQUES FINAIS DO DIA:\n")
            for nome, qtd in sorted(acao['estoques_finais'].items()):
                f.write(f"      • {nome}: {qtd} unidades\n")
            
            f.write("\n")
        
        f.write("=" * 80 + "\n")
        f.write("FIM DO RELATÓRIO\n")
        f.write("=" * 80 + "\n")


def verificar_alertas_vencimento(plano: List[Dict], dias_antecedencia: int = 7) -> List[Dict]:
    """
    Verifica alertas de vencimento próximo durante a simulação.
    
    Args:
        plano: Lista de ações do planejamento
        dias_antecedencia: Dias de antecedência para alertar
    
    Returns:
        Lista de alertas
    """
    alertas = []
    
    for acao in plano:
        if acao['vencimentos']:
            for nome, qtd in acao['vencimentos'].items():
                alertas.append({
                    'dia': acao['dia'],
                    'data': acao['data'],
                    'tipo': 'VENCIMENTO',
                    'insumo': nome,
                    'quantidade': qtd,
                    'mensagem': f"⚠️ {nome}: {qtd} unidades venceram!"
                })
        
        if acao['rupturas']:
            for nome, qtd in acao['rupturas'].items():
                alertas.append({
                    'dia': acao['dia'],
                    'data': acao['data'],
                    'tipo': 'RUPTURA',
                    'insumo': nome,
                    'quantidade': qtd,
                    'mensagem': f"❌ {nome}: {qtd} unidades em falta!"
                })
    
    return alertas
