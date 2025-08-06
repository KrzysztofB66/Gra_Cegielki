import pygame
import sys
import random

# Innowacyjność: poruszające się cegiełki

pygame.init()
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
font = pygame.font.Font(None, 36)


def game():
    # ustawienia paletki
    paddle_width = 110
    paddle_height = 15
    paddle_speed = 1
    paddle_x = screen_width / 2
    paddle_y = screen_height - 50
    paddle = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)

    # ustawienia piłki
    ball_diameter = 15
    ball_speed = 0.5
    ball = pygame.Rect(screen_width / 2, screen_height / 2, ball_diameter, ball_diameter)
    ball_dx = ball_speed
    ball_dy = ball_speed
    ball_x = float(ball.centerx)
    ball_y = float(ball.centery)

    # ustawienia cegły
    brick_width = 60
    brick_height = 15
    brick_colors = [(200, 200, 0), (200, 0, 200), (0, 200, 200), (100, 100, 100), (200, 0, 100)]  # kolory cegiełek
    bricks = []

    score = 0

    # tworzenie cegiełek
    for i in range(10):  # wiersze
        for j in range(20):  # kolumny
            brick_color = random.choice(brick_colors)
            brick = pygame.Rect(j * (brick_width + 10) + 50, i * (brick_height + 5) + 50, brick_width, brick_height)
            bricks.append((brick, brick_color, 1))  # kierunek ruchu cegły

    # główna pętla gry
    running = True
    while running:
        # tworzenie piłki i paletki
        paddle = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)
        ball = pygame.Rect(ball_x, ball_y, ball_diameter, ball_diameter)

        game_over = False
        while not game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    running = False

            # kontrolowanie paletki
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                paddle_x -= paddle_speed
            if keys[pygame.K_RIGHT]:
                paddle_x += paddle_speed
            paddle.left = paddle_x

            # ruch piłki
            ball_x += ball_dx
            ball_y += ball_dy
            ball.centerx = int(ball_x)
            ball.centery = int(ball_y)

            # kolizje paletk piłka
            if ball.left < 0 or ball.right > screen_width:
                ball_dx *= -1
            if ball.top < 0:
                ball_dy *= -1
            if ball.colliderect(paddle):
                ball_dy *= -1

            # kolizje piłka cegły
            for brick, color, direction in bricks:
                if ball.colliderect(brick):
                    ball_dy *= -1
                    bricks.remove((brick, color, direction))
                    score += 1
                    break

            # poruszanie cegieł odbijanie od ścian
            for brick, color, direction in bricks:
                brick.move_ip(direction, 0)
                if brick.right > screen_width:
                    bricks[bricks.index((brick, color, direction))] = (brick, color, -1)
                elif brick.left < 0:
                    bricks[bricks.index((brick, color, direction))] = (brick, color, 1)

            if ball.bottom > screen_height:
                game_over_text = font.render("Game Over", True, (255, 255, 255))
                screen.blit(game_over_text, (screen_width / 2 - game_over_text.get_width() /
                                             2, screen_height / 2 - game_over_text.get_height() / 2))
                pygame.display.flip()
                pygame.time.wait(3000)
                game_over = True

                # restart
                restart_game = font.render("Naciśnij R aby zacząć ponownie albo Q aby wyjść z gry ", True, (255, 255, 255))
                screen.blit(restart_game, (screen_width / 2 - restart_game.get_width() / 2, screen_height / 2 - restart_game.get_height() / 2 + 50))
                pygame.display.flip()

                # czekamy na wybór
                while True:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_r:
                                game()
                            elif event.key ==  pygame.K_q:
                                pygame.quit()
                                sys.exit()

            # rysowanie paletki, piłki, cegiełek
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (255, 255, 255), paddle)
            pygame.draw.ellipse(screen, (255, 255, 255), ball)
            for brick, color, direction in bricks:
                pygame.draw.rect(screen, color, brick)
            pygame.display.flip()

            # wynik
            score_text = font.render("Score: " + str(score), True, (255, 255, 255))
            screen.blit(score_text, (20, 20))

            pygame.display.flip()


def main_menu():  # menu startowe
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game()
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

        screen.fill((0, 0, 0))
        title_text = font.render("Naciśnij SPACE aby rozpocząć albo Q aby wyjść", True, (255, 255, 255))
        screen.blit(title_text, (screen_width / 2 - title_text.get_width() / 2, screen_height /
                                 2 - title_text.get_height() / 2))
        pygame.display.flip()


main_menu()