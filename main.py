import pygame

pygame.init()

tela = pygame.display.set_mode((800, 600))

pygame.display.set_caption("Luz e Sombra")

rodando = True

jogador_x = 90
jogador_y = 90

jogador_largura = 50
jogador_altura = 50

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    tela.fill((30, 30, 30))

    pygame.draw.rect(
        tela,
        (0, 120, 255),
        (jogador_x, jogador_y, jogador_largura, jogador_altura)
    )

    pygame.display.flip()

pygame.quit()