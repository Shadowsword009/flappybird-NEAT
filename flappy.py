import pygame
import os
import random
import neat
import pickle

pygame.init()
pygame.font.init()

# -------------------- Window Settings --------------------
WIN_WIDTH = 800
WIN_HEIGHT = 800
GEN = 0
HIGH_SCORE = 0
PREV_GEN_HIGH = 0
SCORE_THRESHOLD = 500  # save model when reached
SPEED_MULTIPLIER = 10  # number of simulation steps per frame

# --- Load images ---
def load_and_scale_bird(image_name, scale_factor=2):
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

STAT_FONT = pygame.font.SysFont("comicsans", 40)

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
        self.vel = -10
        self.tick_count = 0
        self.height = self.y

    def move(self):
        self.tick_count += 1
        d = self.vel * self.tick_count + 1.0 * (self.tick_count ** 2)
        d *= 0.9
        if -1 < d < 1:
            d = 0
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
def draw_window(win, birds, pipes, base, score, gen, alive):
    global HIGH_SCORE, PREV_GEN_HIGH
    bg_scaled = pygame.transform.scale(BG_IMG, (WIN_WIDTH, WIN_HEIGHT))
    win.blit(bg_scaled, (0, 0))

    for pipe in pipes:
        pipe.draw(win)
    base.draw(win)

    for bird in birds:
        bird.draw(win)

    # HUD
    score_text = STAT_FONT.render(f"Score: {score}", True, (255, 255, 255))
    gen_text = STAT_FONT.render(f"Gen: {gen}", True, (255, 255, 255))
    alive_text = STAT_FONT.render(f"Alive: {alive}", True, (255, 255, 255))
    high_text = STAT_FONT.render(f"High: {HIGH_SCORE}", True, (255, 215, 0))
    prev_text = STAT_FONT.render(f"Prev Gen: {PREV_GEN_HIGH}", True, (180, 180, 180))

    win.blit(score_text, (WIN_WIDTH - score_text.get_width() - 10, 10))
    win.blit(gen_text, (10, 10))
    win.blit(alive_text, (10, 60))
    win.blit(high_text, (10, 110))
    win.blit(prev_text, (10, 160))

    pygame.display.update()

# -------------------- NEAT AI Logic --------------------
def eval_genomes(genomes, config):
    global GEN, HIGH_SCORE, PREV_GEN_HIGH
    GEN += 1
    PREV_GEN_HIGH = HIGH_SCORE

    nets, ge, birds = [], [], []

    for _, genome in genomes:
        genome.fitness = 0
        net = neat.nn.FeedForwardNetwork.create(genome, config)
        nets.append(net)
        birds.append(Bird(150, 350))
        ge.append(genome)

    base = Base(730)
    pipes = [Pipe(900)]
    win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    clock = pygame.time.Clock()
    score = 0
    run = True

    while run and len(birds) > 0:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        # Multiple logic steps per frame (fast-forward)
        for _ in range(SPEED_MULTIPLIER):
            if len(birds) == 0:
                break

            pipe_ind = 0
            if len(pipes) > 1 and birds[0].x > pipes[0].x + pipes[0].PIPE_TOP.get_width():
                pipe_ind = 1

            for x, bird in enumerate(birds):
                bird.move()
                ge[x].fitness += 0.1
                output = nets[x].activate((
                    bird.y,
                    abs(bird.y - pipes[pipe_ind].height),
                    abs(bird.y - pipes[pipe_ind].bottom)
                ))
                if output[0] > 0.5:
                    bird.jump()

            add_pipe = False
            rem = []
            for pipe in pipes:
                pipe.move()
                for x, bird in enumerate(birds):
                    if pipe.collide(bird):
                        ge[x].fitness -= 1
                        birds.pop(x)
                        nets.pop(x)
                        ge.pop(x)
                        break
                if not pipe.passed and any(bird.x > pipe.x for bird in birds):
                    pipe.passed = True
                    add_pipe = True
                if pipe.x + pipe.PIPE_TOP.get_width() < 0:
                    rem.append(pipe)

            if add_pipe:
                score += 1
                for g in ge:
                    g.fitness += 5
                pipes.append(Pipe(WIN_WIDTH + 100))

            # Stop and save when threshold reached
            if score >= SCORE_THRESHOLD:
                print(f"\n🏆 Threshold {SCORE_THRESHOLD} reached! Saving model...\n")
                best_genome = max(ge, key=lambda g: g.fitness, default=None)
                if best_genome:
                    with open("best_model.pkl", "wb") as f:
                        pickle.dump(best_genome, f)
                pygame.quit()
                quit()

            for r in rem:
                pipes.remove(r)

            for x, bird in enumerate(birds):
                if bird.y + bird.img.get_height() >= 730 or bird.y < 0:
                    birds.pop(x)
                    nets.pop(x)
                    ge.pop(x)

        if score > HIGH_SCORE:
            HIGH_SCORE = score

        base.move()
        draw_window(win, birds, pipes, base, score, GEN, len(birds))
        pygame.event.clear()

    # Save best genome at end of generation
    if len(ge) > 0:
        best_genome = max(ge, key=lambda g: g.fitness, default=None)
        if best_genome:
            with open("best_model.pkl", "wb") as f:
                pickle.dump(best_genome, f)
            print(f"💾 Saved best genome of generation {GEN} (fitness: {best_genome.fitness:.2f})")

# -------------------- NEAT Run --------------------
def run_neat(config_path):
    config = neat.config.Config(
        neat.DefaultGenome,
        neat.DefaultReproduction,
        neat.DefaultSpeciesSet,
        neat.DefaultStagnation,
        config_path
    )

    p = neat.Population(config)
    p.add_reporter(neat.StdOutReporter(True))
    p.add_reporter(neat.StatisticsReporter())

    winner = p.run(eval_genomes, 50)
    with open("best_model.pkl", "wb") as f:
        pickle.dump(winner, f)

if __name__ == "__main__":
    local_dir = os.path.dirname(__file__)
    config_path = os.path.join(local_dir, "config-feedforward.txt")
    run_neat(config_path)
