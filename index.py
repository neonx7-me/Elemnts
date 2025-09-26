import pygame


pygame.init()


WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Screen with Rectangle and Text")


WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)


font = pygame.font.SysFont("Arial", 30)

rect = pygame.Rect(250, 150, 100, 60)


running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.draw.rect(screen, GREEN, rect)

    text = font.render("Hello SpriteLab!", True, BLACK)
    screen.blit(text, (180, 50))

    pygame.display.flip()

pygame.quit()
