INTEGRANTES: Antônio Lucas, Bismark e Mateus Carvalho

# Calculando Expressões

Programa que verifica se o resultado de uma equação com somas e subtrações está correto. Quando está errado, mostra o resultado correto.

## Como executar

É necessário ter o Python 3 instalado.

```bash
python calculadora.py
```

Digite a entrada pelo teclado ou redirecione um arquivo:

```bash
python calculadora.py < entrada.txt
```

## Entrada

A primeira linha contém um inteiro `n`, o número de casos de teste. Cada uma das `n` linhas seguintes contém uma equação no formato `[numero][operador][numero]...[=][numero]`, sem espaços. Os operadores são apenas `+` e `-` e os números são inteiros positivos.

## Saída

Para cada caso de teste, o programa exibe:

- `sim`, se o resultado da equação estiver correto;
- `nao X`, se estiver incorreto, sendo `X` o resultado correto.

## Exemplo

Entrada:

```
6
34+2+3-5+2=36
34=34
32+5-2=34
12-2-2-2-2-2-2=0
32-17=32
2-4-3+3+5=500
```

Saída:

```
sim
sim
nao 35
sim
nao 15
nao 3
```
