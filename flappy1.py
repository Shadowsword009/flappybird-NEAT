import pygame
import os
import random

pygame.init()
pygame.font.init()

# -------------------- Window Settings --------------------
WIN_WIDTH = 800
WIN_HEIGHT = 800

# --- Load images ---
def load_and_scale_bird(image_name, scale_factor=1.7):
    img = pygame.image.load(os.path.join("assets", image_name))
    width = int(img.get_width() * scale_factor)
    height = int(img.get_height() * scale_factor)
    return pygame.transform.scale(img, (width, height))

BIRD_IMGS = [
    load_and_scale_bird("yellowbird-upflap.png"),
    load_and_scale_bird("yellowbird-midflap.png"),
    load_and_scale_bird("yellowbird-downflap.png"),
]

PIPE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("assets", "pipe-green.png")))
BASE_IMG = pygame.image.load(os.path.join("assets", "base.png"))
BG_IMG = pygame.image.load(os.path.join("assets", "background-day.png"))

STAT_FONT = pygame.font.SysFont("comicsans", 50)


# -------------------- Bird --------------------
class Bird:
    IMGS = BIRD_IMGS
    MAX_ROTATION = 25
    ROT_VEL = 15
    ANIMATION_TIME = 5

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.tilt = 0
        self.tick_count = 0
        self.vel = 0
        self.height = self.y
        self.img_count = 0
        self.img = self.IMGS[0]

    def jump(self):
        self.vel = -8.5  # stronger jump for smoother upward motion
        self.tick_count = 0
        self.height = self.y

    def move(self):
        self.tick_count += 1
        d = self.vel * self.tick_count + 1.0 * (self.tick_count ** 2)  # softer gravity
        d *= 0.9
        if -1 < d < 1:
            d = 0  # freeze tiny vertical jitter

        if d >= 16:
            d = 16
        

        self.y += d

        if d < 0 or self.y < self.height + 50:
            if self.tilt < self.MAX_ROTATION:
                self.tilt = self.MAX_ROTATION
        else:
            if self.tilt > -90:
                self.tilt -= self.ROT_VEL

    def draw(self, win):
        self.img_count += 1

        # flap cycle
        if self.img_count < self.ANIMATION_TIME:
            self.img = self.IMGS[0]
        elif self.img_count < self.ANIMATION_TIME * 2:
            self.img = self.IMGS[1]
        elif self.img_count < self.ANIMATION_TIME * 3:
            self.img = self.IMGS[2]
        elif self.img_count < self.ANIMATION_TIME * 4:
            self.img = self.IMGS[1]
        else:
            self.img = self.IMGS[0]
            self.img_count = 0

        if self.tilt <= -80:
            self.img = self.IMGS[1]
            self.img_count = self.ANIMATION_TIME * 2

        rotated_image = pygame.transform.rotate(self.img, self.tilt)
        new_rect = rotated_image.get_rect(center=self.img.get_rect(topleft=(self.x, self.y)).center)
        win.blit(rotated_image, new_rect.topleft)

    def get_mask(self):
        return pygame.mask.from_surface(self.img)


# -------------------- Pipe --------------------
class Pipe:
    GAP = 240
    VEL = 5

    def __init__(self, x):
        self.x = x
        self.height = 0
        self.top = 0
        self.bottom = 0
        self.PIPE_TOP = pygame.transform.flip(PIPE_IMG, False, True)
        self.PIPE_BOTTOM = PIPE_IMG
        self.passed = False
        self.set_height()

    def set_height(self):
        self.height = random.randrange(150, 500)
        self.top = self.height - self.PIPE_TOP.get_height()
        self.bottom = self.height + self.GAP

    def move(self):
        self.x -= self.VEL

    def draw(self, win):
        win.blit(self.PIPE_TOP, (self.x, self.top))
        win.blit(self.PIPE_BOTTOM, (self.x, self.bottom))

    def collide(self, bird):
        bird_mask = bird.get_mask()
        top_mask = pygame.mask.from_surface(self.PIPE_TOP)
        bottom_mask = pygame.mask.from_surface(self.PIPE_BOTTOM)

        top_offset = (self.x - bird.x, (self.top - round(bird.y)) - 5)
        bottom_offset = (self.x - bird.x, (self.bottom - round(bird.y)) + 5)

        b_point = bird_mask.overlap(bottom_mask, bottom_offset)
        t_point = bird_mask.overlap(top_mask, top_offset)

        return (t_point is not None) or (b_point is not None)


# -------------------- Base --------------------
class Base:
    VEL = 5
    IMG = pygame.transform.scale(BASE_IMG, (WIN_WIDTH, BASE_IMG.get_height()))
    WIDTH = IMG.get_width()

    def __init__(self, y):
        self.y = y
        self.x1 = 0
        self.x2 = self.WIDTH

    def move(self):
        self.x1 -= self.VEL
        self.x2 -= self.VEL

        if self.x1 + self.WIDTH < 0:
            self.x1 = self.x2 + self.WIDTH
        if self.x2 + self.WIDTH < 0:
            self.x2 = self.x1 + self.WIDTH

    def draw(self, win):
        win.blit(self.IMG, (self.x1, self.y))
        win.blit(self.IMG, (self.x2, self.y))


# -------------------- Drawing --------------------
def draw_window(win, bird, pipes, base, score):
    bg_scaled = pygame.transform.scale(BG_IMG, (WIN_WIDTH, WIN_HEIGHT))
    win.blit(bg_scaled, (0, 0))

    for pipe in pipes:
        pipe.draw(win)
    base.draw(win)
    bird.draw(win)

    text = STAT_FONT.render(f"Score: {score}", True, (255, 255, 255))
    win.blit(text, (WIN_WIDTH - 10 - text.get_width(), 10))

    pygame.display.update()


# -------------------- Game Logic --------------------
def run_game(win):
    bird = Bird(150, 350)
    base = Base(730)
    pipes = [Pipe(900)]  # 🟢 spawn pipe off-screen right
    clock = pygame.time.Clock()

    score = 0
    jump_cooldown = 0
    run = True

    while run:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

        if jump_cooldown > 0:
            jump_cooldown -= 1

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and jump_cooldown == 0:
            bird.jump()
            jump_cooldown = 10

        bird.move()
        base.move()

        add_pipe = False
        rem = []

        for pipe in pipes:
            pipe.move()

            if not pipe.passed and pipe.collide(bird):
                return score  # collision = game over

            # Bird passed the pipe
            if not pipe.passed and pipe.x + pipe.PIPE_TOP.get_width() < bird.x:
                pipe.passed = True
                add_pipe = True

            # Off-screen
            if pipe.x + pipe.PIPE_TOP.get_width() < 0:
                rem.append(pipe)

        # Add new pipe once passed
        if add_pipe:
            score += 1
            pipes.append(Pipe(WIN_WIDTH + 100))  # 🟢 spawn off-screen again

        # Remove old pipes
        for r in rem:
            pipes.remove(r)

        # Ground collision
        if bird.y + bird.img.get_height() >= 730:
            return score

        draw_window(win, bird, pipes, base, score)


# -------------------- Main Loop --------------------
def main():
    pygame.display.set_caption("Flappy Bird — Landscape Mode")
    win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    font_big = pygame.font.SysFont("comicsans", 70)
    font_small = pygame.font.SysFont("comicsans", 40)

    while True:
        score = run_game(win)
        if score == "quit":
            break

        # Game Over Screen
        bg_scaled = pygame.transform.scale(BG_IMG, (WIN_WIDTH, WIN_HEIGHT))
        win.blit(bg_scaled, (0, 0))
        game_over_text = font_big.render("GAME OVER", True, (255, 0, 0))
        score_text = font_small.render(f"Score: {score}", True, (255, 255, 255))
        restart_text = font_small.render("Press R to Restart or ESC to Quit", True, (255, 255, 255))

        win.blit(game_over_text, (WIN_WIDTH // 2 - game_over_text.get_width() // 2, 250))
        win.blit(score_text, (WIN_WIDTH // 2 - score_text.get_width() // 2, 350))
        win.blit(restart_text, (WIN_WIDTH // 2 - restart_text.get_width() // 2, 450))
        pygame.display.update()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        waiting = False
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        pygame.quit()
                        return


if __name__ == "__main__":
    main()
