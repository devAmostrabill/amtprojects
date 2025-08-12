from dataclasses import dataclass
@dataclass
class JogosDados:
    time1: str
    gols1: int
    time2: str
    gols2: int

from dataclasses import dataclass
@dataclass
class Estatisticas:
    time: str
    jogosemcasa: int
    vitoriasemcasa: int
    empatesemcasa: int 
    golsemcasa: int
    jogosfora: int
    vitoriasfora: int
    empatesfora: int 
    golsfora: int
    golstomados: int

from dataclasses import dataclass
@dataclass
class Resultados:
    time: str
    pontos: int
    vitorias: int   
    saldogols: int

def separastr(jogo: str) -> list[str]:
    '''
    Separa informações de uma str dentro de uma nova lista.
    Exemplos:
    >>> separastr('São-Paulo 2 Flamengo 3 \n')
    ['São-Paulo', '2', 'Flamengo', '3']
   
    >>> separastr('Palmeiras 3 Atletico-MG 1')
    ['Palmeiras', '3', 'Atletico-MG', '1']
    '''
    j = 0  
    listajogo = []  
    strn = ''  
    while j < len(jogo):      
        if jogo[j] != ' ':          
            strn = strn + jogo[j]      
        else:          
            listajogo.append(strn)          
            strn = ''      
        j = j + 1  
    if jogo[len(jogo)-1] == '\n':      
        listajogo.append(jogo[len(jogo)-2]) 
    else:      
        listajogo.append(jogo[len(jogo)-1])  
    return listajogo 

def jogostipocomposto(jogo: str) -> JogosDados:
    '''
    Separa informações de uma string em um tipo composto.
    Exemplos:
    >>> jogostipocomposto('São-Paulo 2 Flamengo 3\n')
    JogosDados(time1='São-Paulo', gols1=2, time2='Flamengo', gols2=3)
    
    >>> jogostipocomposto('Palmeiras 3 Atletico-MG 1')
    JogosDados(time1='Palmeiras', gols1=3, time2='Atletico-MG', gols2=1)
    '''
    sublista = separastr(jogo)
    tipojogo = JogosDados(sublista[0], int(sublista[1]), sublista[2], int(sublista[3]))
    return tipojogo

def cadalista(lst: list[str], i: int) -> list[JogosDados]:
    '''Proposito: processa uma lista de jogos em uma lista de tipos compostos.
    Exije que len(lst) > i >= 0
    Exemplos:
    >>> cadalista(['Sao-Paulo 1 Atletico-MG 2\n', 'Flamengo 2 Palmeiras 1\n', 'Palmeiras 0 Sao-Paulo 0\n', 'Atletico-MG 1 Flamengo 2'], 0)
    [JogosDados(time1='Sao-Paulo', gols1=1, time2='Atletico-MG', gols2=2), 
    JogosDados(time1='Flamengo', gols1=2, time2='Palmeiras', gols2=1),
    JogosDados(time1='Palmeiras', gols1=0, time2='Sao-Paulo', gols2=0), 
    JogosDados(time1='Atletico-MG', gols1=1, time2='Flamengo', gols2=2)]

    >>> cadalista(['Corinthians 2 Palmeiras 2\n', 'Flamengo 1 Vasco 3\n'], 0)
    [JogosDados(time1='Corinthians', gols1=2, time2='Palmeiras', gols2=2), 
     JogosDados(time1='Flamengo', gols1=1, time2='Vasco', gols2=3)]
    '''
    if len(lst) <= i:
        resultado: list[JogosDados] = []
    else:
        resultado = [jogostipocomposto(lst[i])] + cadalista(lst, i + 1)
    return resultado

def listaTimes(lst:list[JogosDados]) -> list[str]:
    '''Retorna uma lista com nomes de todos os times participantes, sem repetições.
    Exemplos: 
    >>> listaTimes([JogosDados(time1='Corinthians', gols1=2, time2='Palmeiras', gols2=2), JogosDados(time1='Flamengo', gols1=1, time2='Vasco', gols2=3)])
    ['Corinthians', 'Palmeiras', 'Flamengo', 'Vasco']

    >>> listaTimes([JogosDados(time1='Sao-Paulo', gols1=1, time2='Atletico-MG', gols2=2), 
                    JogosDados(time1='Atletico-MG', gols1=2, time2='Sao-Paulo', gols2=1)])
    ['Sao-Paulo', 'Atletico-MG']
    '''
    lstN: list[str] = []  
    j = 0
    for i in lst:
        while j < len(lstN) and i.time1 != lstN[j]:
            j = j + 1
        if j == len(lstN):
            lstN.append(i.time1)
        j = 0
        while j < len(lstN) and i.time2 != lstN[j]:
            j = j + 1
        if j == len(lstN):
            lstN.append(i.time2)
        j = 0
    return lstN

def resultadoscadatime(tiposC:list[JogosDados], i: str) -> Estatisticas:
    '''Processa a estatistica de um time específico em um tipo composto, sendo esse time específico dado pela str de entrada 'i'
    >>> resultadoscadatime([JogosDados(time1='Corinthians', gols1=2, time2='Palmeiras', gols2=2), JogosDados(time1='Flamengo', gols1=1, time2='Vasco', gols2=3)], 'Corinthians')
    Estatisticas(time='Corinthians',jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=1, jogosfora=0, vitoriasfora=0, empatesfora=0)

    >>> resultadoscadatime([JogosDados(time1='Corinthians', gols1=2, time2='Palmeiras', gols2=2), JogosDados(time1='Flamengo', gols1=1, time2='Vasco', gols2=3)], 'Palemeiras')
    Estatisticas(time='Palmeiras', jogosemcasa=0, vitoriasemcasa=0, empatesemcasa=0, jogosfora=1, vitoriasfora=0, empatesfora=1)
    '''
    jogosemcasa = 0
    vitoriasemcasa = 0
    empatesemcasa = 0
    golsemcasa = 0
    jogosfora = 0
    vitoriasfora = 0
    empatesfora = 0
    golsfora = 0
    golstomados = 0
    for j in tiposC:
        if j.time1 == i:
            if j.gols1 > j.gols2:
                vitoriasemcasa = vitoriasemcasa + 1
            elif j.gols1 == j.gols2:
                empatesemcasa = empatesemcasa + 1
            jogosemcasa = jogosemcasa + 1
            golsemcasa = golsemcasa + j.gols1
            golstomados = golstomados + j.gols2
        elif j.time2 == i:
            if j.gols2 > j.gols1:
                vitoriasfora = vitoriasfora + 1
            elif j.gols2 == j.gols1:
                empatesfora = empatesfora + 1
            jogosfora = jogosfora + 1
            golsfora = golsfora + j.gols2
            golstomados = golstomados + j.gols1
    
    return Estatisticas(i, jogosemcasa, vitoriasemcasa, empatesemcasa, golsemcasa, jogosfora, vitoriasfora, empatesfora, golsfora, golstomados)
 
def lsttipoCresultados(tiposC: list[JogosDados]) -> list[Estatisticas]:
    '''Coleta os golstomados e, em casa / como anfitrião, a quantidade de jogos, vitórias, empates e gols, de cada time. Transformando em uma lista de tipos compostos 'Estatisticas'
    Exemplos:
    >>> lsttipoCresultados([JogosDados(time1='Sao-Paulo', gols1=1, time2='Atletico-MG', gols2=2), 
                    JogosDados(time1='Flamengo', gols1=2, time2='Palmeiras', gols2=1),
                    JogosDados(time1='Palmeiras', gols1=0, time2='Sao-Paulo', gols2=0), 
                    JogosDados(time1='Atletico-MG', gols1=1, time2='Flamengo', gols2=2)])
    [Estatisticas(time='Sao-Paulo', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=1, jogosfora=1, vitoriasfora=0, empatesfora=1, golsfora=0, golstomados=2), 
    Estatisticas(time='Atletico-MG', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=1, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=2, golstomados=3), 
    Estatisticas(time='Flamengo', jogosemcasa=1, vitoriasemcasa=1, empatesemcasa=0, golsemcasa=2, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=2, golstomados=2), 
    Estatisticas(time='Palmeiras', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=1, golsemcasa=0, jogosfora=1, vitoriasfora=0, empatesfora=0, golsfora=1, golstomados=2)]

    >>> lsttipoCresultados([JogosDados(time1='Corinthians', gols1=2, time2='Palmeiras', gols2=2), 
                            JogosDados(time1='Flamengo', gols1=1, time2='Vasco', gols2=3)])
    [Estatisticas(time='Corinthians', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=1, golsemcasa=2, jogosfora=0, vitoriasfora=0, empatesfora=0, golsfora=0, golstomados=2), 
    Estatisticas(time='Palmeiras', jogosemcasa=0, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=0, jogosfora=1, vitoriasfora=0, empatesfora=1, golsfora=2, golstomados=2), 
    Estatisticas(time='Flamengo', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=1, jogosfora=0, vitoriasfora=0, empatesfora=0, golsfora=0, golstomados=3), 
    Estatisticas(time='Vasco', jogosemcasa=0, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=0, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=3, golstomados=1)]
    '''
    lstestatisticas = []
    times = listaTimes(tiposC)
    for i in times:
        lstestatisticas.append(resultadoscadatime(tiposC, i))
    return lstestatisticas

def calculapontos(estatisticas: list[Estatisticas]) -> list[Resultados]:
    '''Varre as estatisticas de cada time calculando suas respectivas pontuações, vitórias totais e saldo de gols incorporando tudo em um tipo composto 'Resultados'
    Exemplos:
    >>> calculapontos([Estatisticas(time='Corinthians', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=1, golsemcasa=2, jogosfora=0, vitoriasfora=0, empatesfora=0, golsfora=0, golstomados=2), 
                       Estatisticas(time='Palmeiras', jogosemcasa=0, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=0, jogosfora=1, vitoriasfora=0, empatesfora=1, golsfora=2, golstomados=2), 
                       Estatisticas(time='Flamengo', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=1, jogosfora=0, vitoriasfora=0, empatesfora=0, golsfora=0, golstomados=3), 
                       Estatisticas(time='Vasco', jogosemcasa=0, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=0, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=3, golstomados=1)])
    [Resultados(time='Corinthians', pontos=1, vitorias=0, saldogols=0), Resultados(time='Palmeiras', pontos=1, vitorias=0, saldogols=0), 
    Resultados(time='Flamengo', pontos=0, vitorias=0, saldogols=-2), Resultados(time='Vasco', pontos=3, vitorias=1, saldogols=2)]

    >>> calculapontos([Estatisticas(time='Sao-Paulo', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=1, jogosfora=1, vitoriasfora=0, empatesfora=1, golsfora=0, golstomados=2), 
                       Estatisticas(time='Atletico-MG', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=0, golsemcasa=1, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=2, golstomados=3)]
    [Resultados(time='Sao-Paulo', pontos=1, vitorias=0, saldogols=-1), Resultados(time='Atletico-MG', pontos=3, vitorias=1, saldogols=0)])
    '''
    resultados = []
    pontos = 0
    for i in estatisticas:
        pontos = (i.vitoriasemcasa + i.vitoriasfora) * 3 + (i.empatesemcasa + i.empatesfora) 
        resultados.append(Resultados(i.time, pontos, i.vitoriasemcasa + i.vitoriasfora, i.golsemcasa + i.golsfora - i.golstomados))
    return resultados

def ordempontos(resultados: list[Resultados]) -> list[Resultados]:
    '''Ordena a lista de resultados de cada time pela maior pontuação
    Exemplos:
    >>> ordempontos([Resultados(time='Sao-Paulo', pontos=1, vitorias=0, saldogols=-1), 
                     Resultados(time='Atletico-MG', pontos=3, vitorias=1, saldogols=0), 
                     Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), 
                     Resultados(time='Palmeiras', pontos=1, vitorias=0, saldogols=-1)])
    [Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), Resultados(time='Atletico-MG', pontos=3, vitorias=1, saldogols=0), 
    Resultados(time='Sao-Paulo', pontos=1, vitorias=0, saldogols=-1), Resultados(time='Palmeiras', pontos=1, vitorias=0, saldogols=-1)]

    >>> ordempontos([Resultados(time='Corinthians', pontos=5, vitorias=1, saldogols=-1), 
                     Resultados(time='Bota-fogo', pontos=2, vitorias=0, saldogols=0), 
                     Resultados(time='Flamengo', pontos=8, vitorias=2, saldogols=2)])
    [Resultados(time='Flamengo', pontos=8, vitorias=2, saldogols=2), Resultados(time='Corinthians', pontos=5, vitorias=1, saldogols=-1), 
     Resultados(time='Bota-fogo', pontos=2, vitorias=0, saldogols=0)]
    '''
    maior = resultados[0]
    i = 0
    j = 0
    k = 0
    while i < len(resultados):
        maior = resultados[i]
        while j < len(resultados):
            if maior.pontos < resultados[j].pontos:
                maior = resultados[j]        
            j = j + 1
        #verifica indice do maior 
        k = i
        while k < (len(resultados)) and maior.pontos != resultados[k].pontos:
            k = k + 1
        #troca as posições da lista
        aux = resultados[i]
        resultados[i] = maior 
        resultados[k] = aux
        i = i + 1
        j = i
    return resultados

def ordemfinal(resultados: list[Resultados]) -> list[Resultados]:
    '''Ordena a lista de times já ordenada por pontuação caso haja empates seguindo os critérios vitórias, saldo de gols e ordem alfabética, nessa ordem
    Exemplos:
    >>> ordemfinal([Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), Resultados(time='Atletico-MG', pontos=6, vitorias=1, saldogols=0), 
                    Resultados(time='Sao-Paulo', pontos=6, vitorias=3, saldogols=-1), Resultados(time='Palmeiras', pontos=6, vitorias=4, saldogols=-1)])]
    [Resultados(time='Palmeiras', pontos=6, vitorias=4, saldogols=-1), Resultados(time='Sao-Paulo', pontos=6, vitorias=3, saldogols=-1), 
    Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), Resultados(time='Atletico-MG', pontos=6, vitorias=1, saldogols=0)]

    >>> ordemfinal([Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), Resultados(time='Atletico-MG', pontos=3, vitorias=1, saldogols=0), 
                     Resultados(time='Sao-Paulo', pontos=1, vitorias=0, saldogols=-1), Resultados(time='Palmeiras', pontos=1, vitorias=0, saldogols=-1)])
    [Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), Resultados(time='Atletico-MG', pontos=3, vitorias=1, saldogols=0), 
    Resultados(time='Palmeiras', pontos=1, vitorias=0, saldogols=-1), Resultados(time='Sao-Paulo', pontos=1, vitorias=0, saldogols=-1)]
    '''
    j = 1
    i = 0
    while i < len(resultados):
        j = i + 1
        while j < len(resultados) and resultados[i].pontos == resultados[j].pontos:
            if resultados[i].vitorias < resultados[j].vitorias:
                aux = resultados[i]
                resultados[i] = resultados[j]
                resultados[j] = aux
            elif resultados[i].vitorias == resultados[j].vitorias:
                if resultados[i].saldogols < resultados[j].saldogols:
                    aux = resultados[i]
                    resultados[i] = resultados[j]
                    resultados[j] = aux
                elif resultados[i].saldogols == resultados[j].saldogols:
                    if resultados[i].time > resultados[j].time:
                        aux = resultados[i]
                        resultados[i] = resultados[j]
                        resultados[j] = aux
            j = j + 1
        i = i + 1
    return resultados

def tabelaordem(resultados: list[Resultados]) -> str:
    '''Cria uma tabela a partir de uma lista de resultados ordenados do primeiro colocado para o último
    Exemplos:
    >>> tabelaordem([Resultados(time='Atletico-MG', pontos=41, vitorias=13, saldogols=17), 
                     Resultados(time='Palmeiras', pontos=35, vitorias=11, saldogols=12), 
                     Resultados(time='Fortaleza', pontos=33, vitorias=9, saldogols=11)])
    'TIME         P  V  S
     Atletico-MG 41 13 17
     Palmeiras   35 11 12
     Fortaleza   33  9 11'
    
    >>> tabelaordem([Resultados(time='Flamengo', pontos=6, vitorias=2, saldogols=2), 
                     Resultados(time='Atletico-MG', pontos=3, vitorias=1, saldogols=0), 
                     Resultados(time='Palmeiras', pontos=1, vitorias=0, saldogols=-1), 
                     Resultados(time='Sao-Paulo', pontos=1, vitorias=0, saldogols=-1)])
    'TIME        P V  S
     Flamengo    6 2  2
     Atletico-MG 3 1  0
     Palmeiras   1 0 -1
     Sao-Paulo   1 0 -1'
    '''
    maiort = resultados[0].time
    maiorp = resultados[0].pontos
    maiorv = resultados[0].vitorias
    maiorsg = resultados[0].saldogols
    
    for i in resultados:
        if i.vitorias > maiorv:
            maiorv = i.vitorias
        if len(str(i.saldogols)) > len(str(maiorsg)):
            maiorsg = i.saldogols  
        if len(i.time) > len(maiort):
            maiort = i.time

    maxcasasp = len(str(maiorp))
    maxcasasv = len(str(maiorv))
    maxcasassg = len(str(maiorsg))

    titulo = 'TIME' + ' ' * (len(maiort) - 4) + ' '* maxcasasp + 'P' + ' '* maxcasasv + 'V' + ' ' * maxcasassg + 'S\n'

    for i in resultados:
        titulo = titulo + (i.time + ' ' * (len(maiort) - (len(i.time) -1))) + ' '*(maxcasasp - len(str(i.pontos))) + str(i.pontos) + ' ' \
        + ' '*(maxcasasv - len(str(i.vitorias))) + str(i.vitorias) + ' ' +' '*(maxcasassg - len(str(i.saldogols))) + str(i.saldogols) + '\n'
    return titulo

def mesmosindices(numeros: list[float], v: float, i: int) -> list[int]:
    '''Cria uma lista com os números dos índices de uma lista de entrada onde um valor 'v' está apartir de indice inicial 'i'
    Exije que len(numeros) > i >= 0
    exemplos:
    >>> mesmosindices([4.0, 2.0, 3.1, 2.0], 2.0, 0)
    [3, 1]

    >>> mesmosindices([], 1, 0)
    []

    >>> memosindices([3.0, 3.5, 5.2], 5.0, 0)
    []
    '''
    if i >= len(numeros):
        resto = []
    else:
        resto = mesmosindices(numeros, v, i + 1)
        if numeros[i] == v:
            resto.append(i)
    return resto

def maioraproveitamento(estatisticas: list[Estatisticas]) -> str:
    '''Encontra o(s) time(s) com maior aproveitamento e calcula quanto é
    >>> maioraproveitamento([Estatisticas(time='Flamengo', jogosemcasa=1, vitoriasemcasa=1, empatesemcasa=0, golsemcasa=2, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=2, golstomados=2), 
                             Estatisticas(time='Palmeiras', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=1, golsemcasa=0, jogosfora=1, vitoriasfora=0, empatesfora=0, golsfora=1, golstomados=2)])
    'O(s) time(s) com maior aproveitamento jogando como anfitrião é(são) FLAMENGO - COM 100% DE APROVEITAMENTO'           

    >>> maioraproveitamento([Estatisticas(time='Atletico-MG', jogosemcasa=7, vitoriasemcasa=5, empatesemcasa=3, golsemcasa=6, jogosfora=8, vitoriasfora=3, empatesfora=3, golsfora=6, golstomados=9), 
                             Estatisticas(time='Palmeiras', jogosemcasa=8, vitoriasemcasa=3, empatesemcasa=1, golsemcasa=4, jogosfora=8, vitoriasfora=6, empatesfora=2, golsfora=7, golstomados=6)])         
    O(s) time(s) com maior aproveitamento jogando como anfitrião é(são) Atletico-MG - COM 85.7% DE APROVEITAMENTO
    '''
    tela = 'O(s) time(s) com maior aproveitamento jogando como anfitrião é(são) '
    maioraprov = (estatisticas[0].vitoriasemcasa * 3 + estatisticas[0].empatesemcasa) / (estatisticas[0].jogosemcasa * 3)
    i = 0
    aprovs = []
    while i < len(estatisticas):
        novoaprov = (estatisticas[i].vitoriasemcasa * 3 + estatisticas[i].empatesemcasa) / (estatisticas[i].jogosemcasa * 3)
        aprovs.append(round(novoaprov, 3))
        if novoaprov > maioraprov:
            maioraprov = novoaprov
        i = i + 1
    indices = mesmosindices(aprovs, round(maioraprov, 3), 0)
    
    for i in indices:
        tela = tela + estatisticas[i].time + ' - '
    tela = tela + 'COM ' + str(round(maioraprov * 100,1)) + '% DE APROVEITAMENTO'
    return tela

def menosvazada(estatisticas: list[Estatisticas]) -> str:
    '''Encontra o(s) time(s) com defesa menos vazada e o menor 'golstomados'
    >>> menosvazada([Estatisticas(time='Flamengo', jogosemcasa=1, vitoriasemcasa=1, empatesemcasa=0, golsemcasa=2, jogosfora=1, vitoriasfora=1, empatesfora=0, golsfora=2, golstomados=2), 
                     Estatisticas(time='Palmeiras', jogosemcasa=1, vitoriasemcasa=0, empatesemcasa=1, golsemcasa=0, jogosfora=1, vitoriasfora=0, empatesfora=0, golsfora=1, golstomados=2)])
    'O(s) time(s) com defesa menos vazada é(são) FLAMENGO - PALMEIRAS - COM 2 GOLS SOFRIDOS'                    
    
    >>> menosvazada([Estatisticas(time='Atletico-MG', jogosemcasa=7, vitoriasemcasa=5, empatesemcasa=3, golsemcasa=6, jogosfora=8, vitoriasfora=3, empatesfora=3, golsfora=6, golstomados=9), 
                     Estatisticas(time='Palmeiras', jogosemcasa=8, vitoriasemcasa=3, empatesemcasa=1, golsemcasa=4, jogosfora=8, vitoriasfora=6, empatesfora=2, golsfora=7, golstomados=6)])
    'O(s) time(s) com defesa menos vazada é(são) Palmeiras - COM 6 GOLS SOFRIDOS'
    '''
    tela = 'O(s) time(s) com defesa menos vazada é(são) '
    maiorvzd = estatisticas[0].golstomados
    i = 0
    vzds: list[float] = []
    while i < len(estatisticas):
        vzds.append(estatisticas[i].golstomados)
        if estatisticas[i].golstomados < maiorvzd:
            maiorvzd = estatisticas[i].golstomados
        i = i + 1
    indices = mesmosindices(vzds, maiorvzd, 0)

    for i in indices:
        tela = tela + estatisticas[i].time + ' - '
    tela = tela + 'COM ' + str(maiorvzd) + ' GOLS SOFRIDOS'
    return tela

import sys
def main():
    # if len(sys.argv) < 2:
    #     print('Nenhum nome de arquivo informado.')
    #     sys.exit(1)

    # if len(sys.argv) > 2:
    #     print('Muitos parâmetros. Informe apenas um nome de arquivo.')
    #     sys.exit(1)
   
    jogos = le_arquivo('resultados.txt')
    #jogos = le_arquivo(sys.argv[1])
    jogosEmtpc = cadalista(jogos, 0)
    estatisticastimes = lsttipoCresultados(jogosEmtpc)
    resultados = calculapontos(estatisticastimes)
    ordenadosp = ordempontos(resultados)
    ordenadosf = ordemfinal(ordenadosp)
    tabela = tabelaordem(ordenadosf)
    aprov = maioraproveitamento(estatisticastimes)
    defesamenos = menosvazada(estatisticastimes)
    print(tabela)
    print(aprov)
    print(defesamenos)
def le_arquivo(nome: str) -> list[str]:
    '''
    Lê o conteúdo do arquivo *nome* e devolve uma lista onde cada elemento     
    representa uma linha.
    '''
    try:
        with open(nome) as f:
            return f.readlines()
           
    except IOError as e:
        print(f'Erro na leitura do arquivo "{nome}": {e.errno} - {e.strerror}.')
        sys.exit(1)


if __name__ == '__main__':
    main()
