#Integrantes: Antônio Lucas, Mateus Carvalho e Bismark
#Problema: 12

def calcular(conta):
    return sum(int(termo) for termo in conta.replace('-', '+-').split('+'))


n = int(input())
for _ in range(n):
    calculo, resultado = input().split('=')
    certo = calcular(calculo)
    print('sim' if certo == int(resultado) else f'nao {certo}')
