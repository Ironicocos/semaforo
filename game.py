import pygame
pygame.init()
height = pygame.display.Info().current_h
width = pygame.display.Info().current_w
pygame.display.set_mode((width, height))
gameState = True
back = 0
pressed = set()
while gameState:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            pressed.add(event.key)
            if event.key == pygame.K_UP:
                print("Pa Arriba")
                back = 1
            if event.key == pygame.K_DOWN:
                print("Pa Abajo")
                back = 1
            if event.key == pygame.K_LEFT:
                print("Pa Izq")
                back = 1
            if event.key == pygame.K_RIGHT:
                print("Pa Der")
                back = 1
            if event.key == pygame.K_SPACE:
                if back == 3:
                    jugando = False
                else:
                    back +=1
            if event.key == pygame.K_ESCAPE:
                gameState = False
            if pygame.K_RETURN in pressed and (pygame.K_LALT in pressed or pygame.K_RALT in pressed):
                print("Alt + Enter")
                width = width / 2
                height = height / 2
                pygame.display.set_mode((800,600))
        if event.type == pygame.KEYUP:
            pressed.discard(event.key)
        
            
pygame.quit()

