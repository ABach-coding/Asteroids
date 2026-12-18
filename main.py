import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

# to start the game: change into the Projects/Asteroid folder, 
# then do: source .venv/bin/activate
# finally start the game with  uv run main.py


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt: float = 0.0
    play_time = 0.0

    # define the different groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # set the Screens up, with title and Icon
    screen = pygame.display.set_icon(pygame.image.load("burning-meteor.svg"))
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids the Game!")
    big_font = pygame.font.Font(None, 32)
    small_font = pygame.font.Font(None, 16)
    start_text = big_font.render("Welcome to Asteroids the Game!", True, "red")
    help_text = small_font.render("Please press any key to start the game.", True, "green")
    start_text_rect = start_text.get_rect()
    help_text_rect = help_text.get_rect()
    start_text_rect.center = (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 - 50)
    help_text_rect.center = (SCREEN_WIDTH // 2 , SCREEN_HEIGHT // 2 + 50)
    clock_text = small_font.render("Timer: ", True, "green")
    clock_text_rect = clock_text.get_rect()
    clock_text_rect.center = (SCREEN_WIDTH - 150, 20)
    score_text = small_font.render(f"Score: ", True, "red")
    score_text_rect = score_text.get_rect()
    score_text_rect.center = (SCREEN_WIDTH - 150, 30)
    life_text = small_font.render(f"Lifecost: 1000 Score", True, "yellow")
    life_text_rect = life_text.get_rect()
    life_text_rect.center = (SCREEN_WIDTH - 120, 45)
    finish_text = small_font.render("To finish the game, press 'q'", True, "yellow")
    finish_text_rect = finish_text.get_rect()
    finish_text_rect.center = (SCREEN_WIDTH - 150, SCREEN_HEIGHT -20)
    
    # setting the different containers for the classes
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()
    first_key_pressed = False
    player_score = 0.0
    player_deaths = 0

    # start_display loop
    while (not first_key_pressed):
        screen.fill("black")
        screen.blits([(start_text, start_text_rect), (help_text, help_text_rect)])
        if True in pygame.key.get_pressed():
            first_key_pressed = True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.display.flip()
        clock.tick()

    # gameplay loop
    while True:
        log_state()
        screen.fill("black")
        clock_text = small_font.render(f"Timer: {play_time / 100}s", True, "green")
        score_text = small_font.render(f"Score: {player_score}", True, "red")
        screen.blits([(clock_text, clock_text_rect), (score_text, score_text_rect), (life_text, life_text_rect)])

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        keys = pygame.key.get_pressed()
        if keys[pygame.K_q]:
            print(f"You won the Game! You survived for {play_time / 100} Sekunden, died {player_deaths} times and earned a score of {player_score}!")
            sys.exit()    
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                player_deaths += 1
                if player_score > 1000 * player_deaths:
                    player_score -= 1000 * player_deaths
                    asteroid.kill()
                    life_text = small_font.render(f"Lifecost: {1000 * player_deaths} Score", True, "yellow")
                else:
                    print(f"Game Over! But you survived for {play_time / 100} Sekunden, died {player_deaths} times and earned a score of {player_score}!")
                    sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    player_score += asteroid.split()
        for drawing in drawable:
            drawing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        play_time += clock.get_rawtime()


if __name__ == "__main__":
    main()
