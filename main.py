from sistema_producao import SistemaProducao
import numpy as np
from MATRICULA import MATRICULA # N vo disponibilizar minha matrícula assim n -_-

def main() -> None:
    print('Iniciando o Programa')
    sistema = SistemaProducao(MATRICULA)
    
    print('\n', '-'*50, '\n', sep='')
    
    print("Produção por fazenda:")
    for i, prod in enumerate(sistema.matriz_producao):
        print(f'Fazenda {i+1}:', prod)
    
    print('\n', '-'*50, '\n', sep='')
    
    print("Totais anuais por fazenda:")
    for i, total in enumerate(sistema.totais_anuais):
        print(f'Fazenda {i+1}:', total)
        
    print('\n', '-'*50, '\n', sep='')
    
    print("Média mensal geral:")
    for i, media in enumerate(sistema.media_mensal):
        print(f'Mês {i}:', media)
    
    print('\n', '-'*50, '\n', sep='')
    
    print("Normalização das produções:")
    for i, norm in enumerate(sistema.matriz_normalizada):
        print(f'Fazenda {i+1}:', norm)
    
    print('\n', '-'*50, '\n', sep='')
    
    print("Produções acima da média geral:")
    print("Média geral:", sistema.media_geral)
    
    for prod in sistema.filtro_acima_media:
        i = np.where(np.isin(sistema.matriz_producao, prod))[0][0]
        print(f'Fazenda {i+1}:', prod)
        
    print('\n', '-'*50, '\n', sep='')
    
    print('Fazenda mais produtiva: n°', sistema.fazenda_mais_produtiva)
    print('Mês mais produtivo: n°', sistema.mes_mais_produtivo)
    
    i, desv = sistema.menor_desvio
    print(f"A fazenda de menor desvio é a de índice {i}, com desvio {desv}")
    
    print('\n', '-'*50, '\n', sep='')

if __name__ == '__main__':
    main()