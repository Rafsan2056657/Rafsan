import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

clock = pygame.time.Clock()
FPS = 60

WHITE = (255, 255, 255)
font = pygame.font.SysFont(None, 40)

player_img = pygame.image.load("player.png")
enemy_img = pygame.image.load("enemy.png")
bullet_img = pygame.image.load("bullet.png")
bg = pygame.image.load("background.png")

player_img = pygame.transform.scale(player_img, (40, 40))
enemy_img = pygame.transform.scale(enemy_img, (40, 40))
bullet_img = pygame.transform.scale(bullet_img, (10, 20))
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

class GameObject:
    def __init__(self, x, y, w, h, image):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = image

    def draw(self):
        screen.blit(self.image, self.rect)


class Player(GameObject):
    def __init__(self):
        super().__init__(WIDTH//2, HEIGHT-60, 40, 40, player_img)
        self.speed = 8

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if self.rect.x < 0:
            self.rect.x = 0
        if self.rect.x > WIDTH - self.rect.width:
            self.rect.x = WIDTH - self.rect.width

class Enemy(GameObject):
    def __init__(self):
        x = random.randint(0, WIDTH - 40)
        super().__init__(x, 0, 40, 40, enemy_img)
        self.speed = random.randint(2, 4)

    def move(self):
        self.rect.y += self.speed
        return self.rect.y > HEIGHT

class Bullet(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 10, 20, bullet_img)
        self.speed = 7

    def move(self):
        self.rect.y -= self.speed

def shoot(player, bullets, score):
    x = player.rect.centerx
    y = player.rect.top

    if score < 10:
        bullets.append(Bullet(x - 5, y))

    elif score < 20:
        bullets.append(Bullet(x - 15, y))
        bullets.append(Bullet(x + 5, y))

    else:
        bullets.append(Bullet(x - 20, y))
        bullets.append(Bullet(x - 5, y))
        bullets.append(Bullet(x + 10, y))


def draw_center(text, y):
    render = font.render(text, True, WHITE)
    rect = render.get_rect(center=(WIDTH//2, y))
    screen.blit(render, rect)


def show_start_screen():
    while True:
        screen.blit(bg, (0, 0))
        draw_center("SPACE SHOOTER", 250)
        draw_center("ENTER Untuk Mulai", 300)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return

def show_game_over(score):
    while True:
        screen.blit(bg, (0, 0))
        draw_center("GAME OVER", 250)
        draw_center(f"Score: {score}", 300)
        draw_center("Tekan R untuk mengulang", 350)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return

def main():
    player = Player()
    enemies = []
    bullets = []
    score = 0

    shoot_delay = 150
    last_shot = 0

    spawn_delay = 1000
    last_spawn = 0

    while True:
        clock.tick(FPS)
        screen.blit(bg, (0, 0))

        current_time = pygame.time.get_ticks()

        if current_time - last_spawn > spawn_delay:
            enemy = Enemy()
            enemy.speed += score // 5
            enemies.append(enemy)
            last_spawn = current_time

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE]:
            if current_time - last_shot > shoot_delay:
                shoot(player, bullets, score)
                last_shot = current_time

        player.move(keys)

        for enemy in enemies[:]:
            if enemy.move():
                enemies.remove(enemy)
                continue

            if player.rect.colliderect(enemy.rect):
                return show_game_over(score)

        for bullet in bullets[:]:
            bullet.move()

            if bullet.rect.y < 0:
                bullets.remove(bullet)
                continue

            for enemy in enemies[:]:
                if bullet.rect.colliderect(enemy.rect):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    score += 1
                    break

        player.draw()

        for enemy in enemies:
            enemy.draw()

        for bullet in bullets:
            bullet.draw()

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.update()

while True:
    show_start_screen()
    main()