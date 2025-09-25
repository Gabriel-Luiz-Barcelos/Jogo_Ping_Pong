import pygame
import random
import sys
import os

pygame.init()

# Tamanho da tela
LARGURA, ALTURA = 530, 800
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo Pong Vertical")

# Carregar fundo
caminho_base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
fundo_img = pygame.image.load(os.path.join(caminho_base, "fundo.png")).convert()
fundo_img = pygame.transform.scale(fundo_img, (LARGURA, ALTURA))

# Cores
RAQUETE_JOGADOR_COR = (0,200,255)
RAQUETE_JOGADOR2_COR = (255,80,80)
RAQUETE_IA_COR = (255,80,80)
BOLA_COR = (255,255,255)
LINHA_COR = (100,100,100)
FONTE_COR = (240,240,240)

# Objetos do jogo
raquete_largura, raquete_altura = 100,15
raquete_jogador = pygame.Rect((LARGURA//2) - (raquete_largura //2), ALTURA - 40, raquete_largura, raquete_altura)
raquete_jogador_2 = pygame.Rect((LARGURA//2) - (raquete_largura //2), 25, raquete_largura, raquete_altura)
raquete_ia = pygame.Rect((LARGURA//2) - (raquete_largura //2), 25, raquete_largura, raquete_altura)
bola = pygame.Rect(LARGURA//2 - 10, ALTURA//2 -10, 20, 20)

# Velocidades
vel_raquete = 7
vel_raquete_ia = 5
vel_bola_x = 7 * random.choice((1, -1)) 
vel_bola_y = 7 * random.choice((1, -1)) 

# Pontuação
pontos_ia = 0
pontos_jogador = 0

# Estado do jogo
modo_jogo = "menu"
modo_jogo_anterior = None

# Fonte e tempo
fonte = pygame.font.Font(None, 60)
clock = pygame.time.Clock()
rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if modo_jogo == "menu":
                if evento.key == pygame.K_1:
                    modo_jogo = "ia"
                    pontos_ia = pontos_jogador = 0
                elif evento.key == pygame.K_2:
                    modo_jogo = "multi"
                    pontos_ia = pontos_jogador = 0

    # MENU
    if modo_jogo == "menu":
        TELA.blit(fundo_img, (0, 0))  
        titulo = fonte.render("PING PONG", True, FONTE_COR)
        opcao1 = fonte.render("1 - Jogador vs IA", True, FONTE_COR)
        opcao2 = fonte.render("2 - Jogador vs Jogador", True, FONTE_COR)
        
        TELA.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 200))
        TELA.blit(opcao1, (LARGURA//2 - opcao1.get_width()//2, 300))
        TELA.blit(opcao2, (LARGURA//2 - opcao2.get_width()//2, 360))
        pygame.display.flip()

    # JOGADOR VS IA
    elif modo_jogo == "ia":
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and raquete_jogador.left > 0:
            raquete_jogador.x -= vel_raquete
        elif teclas[pygame.K_RIGHT] and raquete_jogador.right < LARGURA:
            raquete_jogador.x += vel_raquete

        # Movimento IA
        if vel_bola_y < 0:
            if raquete_ia.centerx < bola.centerx and raquete_ia.right < LARGURA:
                raquete_ia.x += vel_raquete_ia    
            elif raquete_ia.centerx > bola.centerx and raquete_ia.left > 0:
                raquete_ia.x -= vel_raquete_ia    

        # Movimento bola
        bola.x += vel_bola_x       
        bola.y += vel_bola_y

        if bola.left <= 0 or bola.right >= LARGURA:
            vel_bola_x *= -1

        if bola.colliderect(raquete_jogador) and vel_bola_y > 0:
            vel_bola_y *= -1
        if bola.colliderect(raquete_ia) and vel_bola_y < 0:
            vel_bola_y *= -1

        # Pontuação
        if bola.top <= 0:
            pontos_jogador += 1
            bola.center = (LARGURA//2, ALTURA//2)
            vel_bola_x *= random.choice((1, -1))
            vel_bola_y *= random.choice((1, -1))

        if bola.bottom >= ALTURA:
            pontos_ia += 1
            bola.center = (LARGURA//2, ALTURA//2)
            vel_bola_x *= random.choice((1, -1))
            vel_bola_y *= random.choice((1, -1))

        if pontos_ia > 3 or pontos_jogador > 3:
            modo_jogo_anterior = "ia"
            modo_jogo = "fim"

        # Desenhar
        TELA.blit(fundo_img, (0, 0))           
        pygame.draw.line(TELA, LINHA_COR, (0, ALTURA//2), (LARGURA, ALTURA//2), 3)
        pygame.draw.rect(TELA, RAQUETE_JOGADOR_COR, raquete_jogador, border_radius=8)
        pygame.draw.rect(TELA, RAQUETE_IA_COR, raquete_ia, border_radius=8)
        pygame.draw.ellipse(TELA, BOLA_COR, bola)

        pontos_txt_jogador = fonte.render(str(pontos_jogador), True, FONTE_COR)
        pontos_txt_ia = fonte.render(str(pontos_ia), True, FONTE_COR)
        TELA.blit(pontos_txt_ia, (LARGURA//2 - pontos_txt_ia.get_width() // 2 , 80))
        TELA.blit(pontos_txt_jogador, (LARGURA//2 - pontos_txt_jogador.get_width() // 2 , ALTURA - 120))

        pygame.display.flip()

    # MULTIPLAYER
    elif modo_jogo == "multi":
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and raquete_jogador.left > 0:
            raquete_jogador.x -= vel_raquete
        elif teclas[pygame.K_RIGHT] and raquete_jogador.right < LARGURA:
            raquete_jogador.x += vel_raquete

        if teclas[pygame.K_a] and raquete_jogador_2.left > 0:
            raquete_jogador_2.x -= vel_raquete
        elif teclas[pygame.K_d] and raquete_jogador_2.right < LARGURA:
            raquete_jogador_2.x += vel_raquete

        bola.x += vel_bola_x       
        bola.y += vel_bola_y

        if bola.left <= 0 or bola.right >= LARGURA:
            vel_bola_x *= -1

        if bola.colliderect(raquete_jogador) and vel_bola_y > 0:
            vel_bola_y *= -1
        if bola.colliderect(raquete_jogador_2) and vel_bola_y < 0:
            vel_bola_y *= -1

        if bola.top <= 0:
            pontos_jogador += 1
            bola.center = (LARGURA//2, ALTURA//2)
            vel_bola_x *= random.choice((1, -1))
            vel_bola_y *= random.choice((1, -1))

        if bola.bottom >= ALTURA:
            pontos_ia += 1
            bola.center = (LARGURA//2, ALTURA//2)
            vel_bola_x *= random.choice((1, -1))
            vel_bola_y *= random.choice((1, -1))

        if pontos_ia > 3 or pontos_jogador > 3:
            modo_jogo_anterior = "multi"
            modo_jogo = "fim"

        TELA.blit(fundo_img, (0, 0))           
        pygame.draw.line(TELA, LINHA_COR, (0, ALTURA//2), (LARGURA, ALTURA//2), 3)
        pygame.draw.rect(TELA, RAQUETE_JOGADOR_COR, raquete_jogador, border_radius=8)
        pygame.draw.rect(TELA, RAQUETE_JOGADOR2_COR, raquete_jogador_2, border_radius=8)
        pygame.draw.ellipse(TELA, BOLA_COR, bola)

        pontos_txt_jogador = fonte.render(str(pontos_jogador), True, FONTE_COR)
        pontos_txt_ia = fonte.render(str(pontos_ia), True, FONTE_COR)
        TELA.blit(pontos_txt_ia, (LARGURA//2 - pontos_txt_ia.get_width() // 2 , 80))
        TELA.blit(pontos_txt_jogador, (LARGURA//2 - pontos_txt_jogador.get_width() // 2 , ALTURA - 120))

        pygame.display.flip()

    # FIM DO JOGO
    elif modo_jogo == "fim":
        TELA.blit(fundo_img, (0, 0))

        if pontos_jogador > 3:
            vencedor_txt = "Jogador 1 venceu!" if modo_jogo_anterior == "multi" else "Jogador venceu!"
        else:
            vencedor_txt = "Jogador 2 venceu!" if modo_jogo_anterior == "multi" else "IA venceu!"

        texto_vencedor = fonte.render(vencedor_txt, True, FONTE_COR)
        instrucao = fonte.render("R - Reiniciar | ESC - Sair", True, (180, 180, 180))

        TELA.blit(texto_vencedor, (LARGURA//2 - texto_vencedor.get_width()//2, ALTURA//2 - 40))
        TELA.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, ALTURA//2 + 30))
        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = False
                elif evento.key == pygame.K_r:
                    # Resetar
                    bola.center = (LARGURA//2, ALTURA//2)
                    pontos_ia = pontos_jogador = 0
                    raquete_jogador.x = raquete_jogador_2.x = raquete_ia.x = (LARGURA // 2 - raquete_largura // 2)
                    vel_bola_x = 7 * random.choice((1, -1))
                    vel_bola_y = 7 * random.choice((1, -1))
                    modo_jogo = "menu"

    clock.tick(60)

pygame.quit()
