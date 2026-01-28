import pygame
import time
import random


pygame.init()

#configuração da tela
largura = 600
altura = 400
tela = pygame.display.set_mode((largura, altura))

#cores do jogo

BRANCO = (255, 255, 255)
ROSA = (245, 39, 190)
PRETO = (0, 0, 0)
AZU = (41, 96, 97)

#relógio de frames por segundo

clock = pygame.time.Clock()
velocidade = 15

#tamanho do bloco

tamanho_bloco = 20

#fonte

fonte = pygame.font.SysFont(None, 35)

#function de pontuação

def mostrar_pontuacao(pontos):
    texto = f"Pontos: {pontos}"
    valor = fonte.render(texto, True, ROSA)
    tela.blit(valor, [10, 10]) # exibir o ponto no canto esquerdo

#função de gameplay

def posicao():
    x = largura // 2 # posição inicial
    y = altura // 2
    x_moviment = 0
    y_moviment = 0

    cobra = [] # lista pra armazenar os blocos
    comprimento_cobra = 1 # um bloco

    #posição aleatoria para a comida

    comida_x = round(random.randrange(0, largura - tamanho_bloco) / 20) * 20
    comida_y = round(random.randrange(0, altura - tamanho_bloco) / 20) * 20

    fim_de_jogo = False

    while not fim_de_jogo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_de_jogo = True
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    x_moviment = -tamanho_bloco
                    y_moviment = 0
                elif evento.key == pygame.K_RIGHT:
                    x_moviment = tamanho_bloco
                    y_moviment = 0
                elif evento.key == pygame.K_UP:
                    y_moviment = -tamanho_bloco
                    x_moviment = 0
                elif evento.key == pygame.K_DOWN:
                    y_moviment = tamanho_bloco
                    x_moviment = 0
        #atualizar a posição da cobra  
        x += x_moviment         
        y += y_moviment
        
        #verificar se a cobra bateu na borda
        if x >= largura or x < 0 or y >= altura or y < 0:
            fim_de_jogo = True

        tela.fill(BRANCO)
        pygame.draw.rect(tela, ROSA, [comida_x, comida_y, tamanho_bloco, tamanho_bloco])
        cabeca = []
        cabeca.append(x)
        cabeca.append(y)
        cobra.append(cabeca)

        if len(cobra) > comprimento_cobra:
            del cobra[0]
        
        #verificar se a cobra bateu em si mesma

        for bloco in cobra[:-1]:
            if bloco == cabeca:
                fim_de_jogo = True
        
        #desenhar todos os blocos da cobra

        for bloco in cobra:
            pygame.draw.rect(tela, AZU, [bloco[0], bloco[1], tamanho_bloco, tamanho_bloco])
        
        #mostrar pontuação

        mostrar_pontuacao(comprimento_cobra - 1)

        pygame.display.update()

        #verificar se a cobra comeu a comida

        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, largura - tamanho_bloco) / 20) * 20
            comida_y = round(random.randrange(0, altura - tamanho_bloco) / 20) * 20
            comprimento_cobra += 1
        
        clock.tick(velocidade)
    
    #game over

    tela.fill(BRANCO)
    mensagem = fonte.render(
    f"GAME OVER - PONTOS: {comprimento_cobra - 1}",
    True,
    ROSA
)
    tela.blit(mensagem, [largura / 6, altura / 3])
    pygame.display.update()
    time.sleep(3)
    pygame.quit()

posicao()







        








