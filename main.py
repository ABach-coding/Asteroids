import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt: float = 0.0

    # define the different groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # set the Screen up, with title and Icon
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
    
    # setting the different containers for the classes
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()
    first_key_pressed = False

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

    # gameplay loop
    while True:
        log_state()
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
        for drawing in drawable:
            drawing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
