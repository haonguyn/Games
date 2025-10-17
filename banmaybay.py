import pygame
import random
import sys

# Khởi tạo
pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎯 Bắn Máy Bay Mini")
clock = pygame.time.Clock()

# Màu
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Tải hình
player_img = pygame.Surface((40, 40))
player_img.fill((0, 255, 0))

enemy_img = pygame.Surface((40, 40))
enemy_img.fill((255, 0, 0))

bullet_img = pygame.Surface((5, 10))
bullet_img.fill((255, 255, 0))

# Lớp máy bay
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = player_img
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 50))
        self.speed = 5

    def update(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

# Lớp đạn
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = bullet_img
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        self.rect.y -= 8
        if self.rect.bottom < 0:
            self.kill()

# Lớp kẻ thù
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = enemy_img
        self.rect = self.image.get_rect(center=(random.randint(20, WIDTH-20), -40))
        self.speed = random.randint(2, 4)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()

# Nhóm sprite
player = Player()
player_group = pygame.sprite.Group(player)
bullets = pygame.sprite.Group()
enemies = pygame.sprite.Group()

# Game loop
score = 0
font = pygame.font.SysFont(None, 28)
spawn_timer = 0
running = True

while running:
    clock.tick(60)
    screen.fill(BLACK)

    # Sự kiện
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Điều khiển & bắn
    keys = pygame.key.get_pressed()
    player.update(keys)

    if keys[pygame.K_SPACE]:
        if len(bullets) < 5:  # tránh spam
            bullet = Bullet(player.rect.centerx, player.rect.top)
            bullets.add(bullet)

    bullets.update()
    enemies.update()

    # Tạo địch
    spawn_timer += 1
    if spawn_timer >= 30:
        enemies.add(Enemy())
        spawn_timer = 0

    # Kiểm tra va chạm
    hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
    score += len(hits)

    if pygame.sprite.spritecollide(player, enemies, False):
        game_over_text = font.render("💀 Game Over!", True, WHITE)
        screen.blit(game_over_text, (WIDTH//2 - 60, HEIGHT//2))
        pygame.display.flip()
        pygame.time.delay(2000)
        running = False

    # Vẽ
    player_group.draw(screen)
    bullets.draw(screen)
    enemies.draw(screen)

    score_text = font.render(f"Điểm: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
sys.exit()
