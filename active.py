import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))

sprite1 = pygame.Rect(100, 100, 50, 50)
sprite2 = pygame.Rect(600, 400, 50, 50)
block = pygame.Rect(350, 250, 100, 100)

color1 = (255, 165, 0)
color2 = (0, 255, 0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        sprite1.y -= 5
    if keys[pygame.K_s]:
        sprite1.y += 5

    if keys[pygame.K_UP]:
        sprite2.y -= 5
    if keys[pygame.K_DOWN]:
        sprite2.y += 5

    if sprite1.colliderect(block):
        color1 = (0, 0, 255)
    else:
        color1 = (255, 165, 0)

    if sprite2.colliderect(block):
        color2 = (255, 0, 0)
    else:
        color2 = (0, 255, 0)

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 0, 0), block)
    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)

    pygame.display.update()

pygame.quit()