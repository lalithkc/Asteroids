from constants import SCREEN_WIDTH, SCREEN_HEIGHT
import pygame
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
import sys
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    score = 0
    
    revealed_code_words = {50: False, 100: False, 150: False, 200: False}
    
    try:
        font = pygame.font.Font(None, 36) 
    except pygame.error:
        font = pygame.font.SysFont(None, 36)
        
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroidfield1 = AsteroidField()
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    
    clock = pygame.time.Clock()
    dt = 0
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        
        def check_for_code_words():
            code_words_map = {
                20: "Piṟantanāḷ", 
                40: "vāḻttukkaḷ", 
                60: "iṭiyiṉ", 
                80: "kaṭavuḷē"
            }
            for threshold, code_word in code_words_map.items():
                if score >= threshold and not revealed_code_words[threshold]:
                    print(f"\n*** Code Word Unlocked: {code_word} ***\n")
                    log_event(f"code_word_unlocked_{code_word}")
                    revealed_code_words[threshold] = True

        check_for_code_words()

        for thing in drawable:
            thing.draw(screen)
        for thing in updatable:
            thing.update(dt)
            
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    score_value = asteroid.get_score_value()
                    score += score_value
                    asteroid.split()
                    
        for thing in asteroids:
            if thing.collides_with(player):
                print("Game over!")
                sys.exit()
                
        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
