# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · biblioteca LOCAL de pausas e exercícios para a vista (o doug tem visão sensível). Claude, 01/12/2026.
Sem busca na internet em tempo de uso: a lista é fixa, com fonte e nível de evidência de cada item. São cuidados de conforto, não tratamento e não têm relação com acertar números.
Textos escritos por mim em palavras próprias a partir das fontes (pesquisa online de 01/12/2026)."""

AVISO = ("Pausas e exercícios de conforto para quem passa tempo olhando tela. Não tratam doença nem corrigem a visão. Se o incômodo continuar depois das pausas, procure um oftalmologista.")

EXERCICIOS = [
    {"id": "vinte", "titulo": "Regra 20-20-20", "duracao_s": 20, "nivel": "recomendação de oftalmologistas",
     "passos": ["A cada 20 minutos de tela, pare.", "Olhe para algo longe (uns 6 metros) por 20 segundos.", "Se não der para ver longe, feche os olhos pelos mesmos 20 segundos."],
     "fonte": "https://aao.org/newsroom/news-releases/detail/protect-your-eyes-in-home-office",
     "nota": "A própria imprensa especializada lembra que há pouca pesquisa sobre o efeito exato, mas associações de oftalmologia e optometria recomendam como regra prática."},
    {"id": "piscar", "titulo": "Piscar de propósito", "duracao_s": 20, "nivel": "recomendação de oftalmologistas",
     "passos": ["Feche os olhos devagar, como se fosse dormir.", "Abra devagar.", "Repita umas dez vezes."],
     "fonte": "https://aao.org/newsroom/news-releases/detail/protect-your-eyes-from-too-much-screen-time",
     "nota": "Olhar para a tela reduz bastante a frequência de piscadas, o que seca os olhos."},
    {"id": "distancia", "titulo": "Distância e altura da tela", "duracao_s": 30, "nivel": "recomendação de oftalmologistas",
     "passos": ["Deixe a tela a um braço de distância (cerca de 45 a 65 cm).", "Deixe o olhar um pouco para baixo, com o topo da tela na altura dos olhos.", "Evite reflexo de janela ou lâmpada na tela."],
     "fonte": "https://aao.org/newsroom/news-releases/detail/protect-your-eyes-in-home-office", "nota": "Ajuste feito uma vez serve para o dia todo."},
    {"id": "foco", "titulo": "Trocar o foco de perto para longe", "duracao_s": 40, "nivel": "sem evidência forte (conforto)",
     "passos": ["Estique o polegar na frente do rosto e olhe para a unha por 5 segundos.", "Olhe para um ponto distante por 5 segundos.", "Repita 5 vezes."],
     "fonte": "https://www.which.co.uk/news/article/quick-and-easy-ways-to-reduce-digital-eye-strain-aShNu2j1JEd2", "nota": "Comum em guias de conforto; os estudos sobre exercícios desse tipo são fracos."},
    {"id": "palma", "titulo": "Descansar os olhos com as palmas", "duracao_s": 60, "nivel": "sem evidência forte (conforto)",
     "passos": ["Esfregue as mãos para aquecê-las.", "Cubra os olhos fechados com as palmas em concha, sem apertar.", "Respire devagar por um minuto, no escuro."],
     "fonte": "https://www.which.co.uk/news/article/quick-and-easy-ways-to-reduce-digital-eye-strain-aShNu2j1JEd2", "nota": "Serve de pausa e relaxamento; não há prova de que melhore a visão."},
    {"id": "luz", "titulo": "Conforto da luz e do contraste", "duracao_s": 30, "nivel": "recomendação de oftalmologistas",
     "passos": ["Ajuste o brilho da tela perto do brilho do ambiente.", "Aumente o tamanho da letra se precisar apertar os olhos (o botão A+ do programa faz isso).", "Evite treinar no escuro total com tela clara."],
     "fonte": "https://www.health.harvard.edu/staying-healthy/effective-tips-for-reducing-eye-strain",
     "nota": "A American Academy of Ophthalmology não recomenda óculos que bloqueiam luz azul para cansaço de tela: não há prova de que a luz azul da tela cause o problema."},
]
