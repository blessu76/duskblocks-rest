---
title: Fim de jogo com 31 casas livres
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: pt-BR
translation_of: ko
description: Em um dos nossos testes do modo Infinito, metade do tabuleiro está vazia. Ainda há duas peças na bandeja, mas colocar a de uma casa só já é a última jogada.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/thirty-one-empty-cells/)

À primeira vista, parece que a partida ainda vai durar um bom tempo. Só 32 casas do tabuleiro de 8×8 estão ocupadas. Na bandeja sobraram uma peça de uma casa só e um quadrado de 2×2. Quantas jogadas ainda dá para fazer?

## As casas vazias se tocam pelos cantos

Montamos esse tabuleiro para testar quando termina uma partida no modo **Infinito**. Comece no canto superior esquerdo e coloque um bloco a cada duas casas, alternando uma ocupada e uma vazia. Na fileira seguinte, comece com uma casa vazia. Alterne assim por oito fileiras até formar um tabuleiro de xadrez.

Escolha uma casa vazia. Olhe uma casa acima, abaixo, à direita e à esquerda. Todas as vizinhas que ficam nessas direções estão ocupadas. Para chegar a outra casa vazia em um passo, só indo na diagonal.

## A segunda casa da esquerda

No teste, colocamos a peça de uma casa só nessa posição da fileira de cima. Agora há cinco blocos na fileira e cinco na coluna dessa peça. Nenhuma linha some, então não se abre espaço novo.

Ainda há **31 casas vazias**. O quadrado precisa de duas casas livres lado a lado e mais duas logo abaixo delas. Não dá nem para achar o primeiro par. A partida acaba aqui.

## E se você escolher outra casa?

O resultado é o mesmo. No início, cada fileira e cada coluna tinham só quatro blocos. Acrescentar uma casa não basta para completar nenhuma linha. Você tinha 32 lugares para escolher e uma única jogada pela frente.
