import numpy as np
from numpy.typing import NDArray

class SistemaProducao():
    def __init__(self, matricula: int) -> None:
        self.__matriz_producao = self.gerar_matriz_producao(matricula)        
    
    def gerar_matriz_producao(self, matricula, fazendas=50, meses=12):
        np.random.seed(matricula)
        matriz = np.zeros((fazendas, meses))
        for fazenda in range(50):
            base = 80 + (matricula % 100) + fazenda * 2
            variacao = np.random.normal(0, 10, 12)
            matriz[fazenda, :] = np.maximum(base + variacao, 20)
        return matriz
    
    @property
    def matriz_producao(self) -> NDArray[np.float64]:
        return self.__matriz_producao
        
    @property
    def shape(self) -> tuple[int, int]:
        return self.matriz_producao.shape
    
    @property
    def totais_anuais(self) -> NDArray[np.float64]:
        return np.sum(self.matriz_producao, axis=1)

    @property
    def media_mensal(self) -> NDArray[np.float64]:
        return np.sum(self.matriz_producao, axis=0)/self.shape[0]
    
    @property
    def media_geral(self) -> np.float64:
        return np.sum(self.media_mensal)/self.shape[1]
    
    @property
    def fazenda_mais_produtiva(self) -> np.int64:
        return np.argmax(self.totais_anuais)
    
    @property
    def mes_mais_produtivo(self) -> np.int64:
        return np.argmax(np.sum(self.matriz_producao, axis=0))

    @property
    def matriz_normalizada(self) -> NDArray[np.float64]:
        min_val, max_val = np.min(self.matriz_producao), np.max(self.matriz_producao) 
        return (self.matriz_producao - min_val)/(max_val-min_val)
    
    @property
    def filtro_acima_media(self) -> NDArray[np.float64]:
        media_fazendas = self.totais_anuais/self.shape[1]
        acima = media_fazendas >= self.media_geral
        return self.matriz_producao[acima, :]
    
    @property
    def menor_desvio(self) -> tuple[np.int64, np.float64]:
        standard_deviations = np.std(self.matriz_producao, axis=1)
        return np.argmin(standard_deviations), np.min(standard_deviations)

if __name__ == '__main__':
    from MATRICULA import MATRICULA # N vo disponibilizar minha matrícula assim n -_-
    sist = SistemaProducao(MATRICULA)
    
    print('aaaaaa')
    print()
    print('sist.matriz_producao = ')
    for linha in sist.matriz_producao:
        print(linha.tolist())
    print('-'*50)
    print(f'{sist.shape = }')
    print('-'*50)
    print(f'{sist.totais_anuais = }')
    print('-'*50)
    print(f'{sist.media_mensal = }')
    print('-'*50)
    print(f'{sist.media_geral = }')
    print('-'*50)
    print(f'{sist.fazenda_mais_produtiva = }')
    print('-'*50)
    print(f'{sist.mes_mais_produtivo = }')
    print('-'*50)
    print('sist.matriz_normalizada = ')
    for linha in sist.matriz_normalizada:
        print(linha.tolist())
    print('-'*50)
    print('sist.filtro_acima_media = ')
    for linha in sist.filtro_acima_media:
        print(linha.tolist())
    print('-'*50)
    print(f'{sist.menor_desvio = }')