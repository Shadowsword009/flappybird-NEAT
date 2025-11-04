import pygame, pickle, neat
from flappy import Bird, Pipe, Base, BG_IMG, WIN_WIDTH, WIN_HEIGHT, draw_window

with open("best_model.pkl", "rb") as f:
    best_genome = pickle.load(f)

config = neat.config.Config(
    neat.DefaultGenome,
    neat.DefaultReproduction,
    neat.DefaultSpeciesSet,
    neat.DefaultStagnation,
    "config-feedforward.txt"
)
net = neat.nn.FeedForwardNetwork.create(best_genome, config)

win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
bird = Bird(150, 350)
base = Base(730)
pipes = [Pipe(600)]
score = 0

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    output = net.activate((bird.y, abs(bird.y - pipes[0].height), abs(bird.y - pipes[0].bottom)))
    if output[0] > 0.5:
        bird.jump()
    bird.move()
    base.move()
    for pipe in pipes:
        pipe.move()
        if pipe.x + pipe.PIPE_TOP.get_width() < 0:
            pipes.remove(pipe)
        if not pipe.passed and pipe.x < bird.x:
            pipe.passed = True
            score += 1
            pipes.append(Pipe(WIN_WIDTH + 100))
    draw_window(win, [bird], pipes, base, score, 0, 1)
pygame.quit()
