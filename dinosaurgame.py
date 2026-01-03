import pygame, os, pyautogui, random
from pygame.locals import *
pygame.init()
pygame.font.init()
clock = pygame.time.Clock()
fps = 60
pygame.mixer.init() #mixer is used for sound
# print(pyautogui.size())
WIDTH, HEIGHT = pyautogui.size()
sw, sh = WIDTH // 12, HEIGHT // 12
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("chrome dinosaur")
ground = pygame.transform.scale(pygame.image.load("images/floor2.png"), (WIDTH * 1.5, HEIGHT / 4))
bg = pygame.transform.scale(pygame.image.load("images\grey.jpg"), (WIDTH * 1.5, HEIGHT * 3 / 4))
groundpose = 0
scroll = 4
flying = False
gameover = False
cactusgap = 700
cactusfrequency = 5000
lastcactus = pygame.time.get_ticks() - cactusfrequency 
score = 0
madeupscore = 0
pastcactus = False
font = pygame.font.SysFont("Arial", 40)
lifes = 5
gamestate = "start"
font1 = pygame.font.SysFont("Arial", 30)
font2 = pygame.font.SysFont("Arial", 60)

class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("images\chromedino\chromedino2.png")
        self.image = pygame.transform.scale(self.image, (200, 200))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def update(self):
        self.rect.x -= scroll
        if self.rect.right < 0:
            self.kill()
       
            

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.images = []
        for i in range(2):
            self.images.append(pygame.transform.scale(pygame.image.load(f'images\chromedino\dino{i + 1}.png'), (150, 150)))
            
        self.image = self.images[0]
        self.rect = self.image.get_rect()
        self.index = 0
        self.counter = 0
        self.rect.y = 50
        self.rect.x = 60
        self.velocity = 0
    def update(self):
        if flying:
            self.velocity += 0.5
            # print(self.velocity, self.rect.y)
            if self.velocity >= 8:
                self.velocity = 8
            # if self.rect.bottom < HEIGHT*3/4:
            self.rect.y += self.velocity
            if pygame.mouse.get_pressed()[0] == 1:
                self.velocity = -20
            if self.rect.y > HEIGHT*3/4 - 50 :
                self.rect.y = HEIGHT*3/4 - 50
        if not gameover:   
            self.image = self.images[self.index]
            self.counter += 1
            # print(self.index)
            flap_cooldown = 20
            if self.counter > flap_cooldown:
                self.counter = 0
                if self.index < 2:
                    self.index += 1
                if self.index == 2:
                    self.index = 0
            if self.rect.top < 0:
                self.rect.top = 0
    
group = pygame.sprite.Group()
flappy = Bird()
group.add(flappy)

cactusgroup = pygame.sprite.Group()


while True:
    clock.tick(fps)
    screen.blit(bg, (groundpose, 0))
    screen.blit(ground, (groundpose, HEIGHT - HEIGHT / 4))
    group.draw(screen)
    cactusgroup.draw(screen)
    if flying and not gameover:
        madeupscore += 1
        score = madeupscore//6
        timenow = pygame.time.get_ticks()
        cactusgroup.update()
        if timenow > lastcactus + cactusfrequency:
            bpipe = Pipe(WIDTH, HEIGHT * 3 / 4 - 175)
            cactusgroup.add(bpipe)
            # cactusgroup.add(tpipe) 
            lastcactus = timenow
        flappy.update()
        groundpose -= scroll
        if groundpose <= -400:
            groundpose = 0
    if pygame.sprite.groupcollide(group, cactusgroup, False, False):
        gameover = True
        gamestate = 'end'
        # lifes - 1
        # if lifes <= 0:
            # gameover = True
    # if len(cactusgroup) > 0:
    #     if flappy.rect.left > cactusgroup.sprites()[0].rect.left and flappy.rect.right < cactusgroup.sprites()[0].rect.right and not pastcactus:
    #         pastcactus = True
    #         if flappy.rect.left > cactusgroup.sprites()[0].rect.right and pastcactus:
    #             score += 10
    #             pastcactus = False
    # livesfont = font.render(f"lives - {lifes}", 1, "black")
    # screen.blit(livesfont, (50, 100)) 
        
    scorefont = font.render(f"score - {score}", 1, "black")
    screen.blit(scorefont, (50, 50)) 
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            
            exit(0)
        if e.type == pygame.MOUSEBUTTONDOWN and flying == False and gameover == False:
            flying = True
        if e.type == pygame.KEYDOWN:
            if gamestate == 'end' and e.key == pygame.K_SPACE:
                gameover = False
                gamestate = 'start'
                flying = False
                cactusgroup.empty()
                madeupscore = 0
             
            
    if gamestate == "start" and not flying:
        stext = font1.render("press the screen to make the dinosaur jump", 1, "black")
        stext2 = font1.render("make sure to avoid all cactuses!", 1, "black")
        stext3 = font1.render("press space to start!", 1, "black")
        screen.blit(stext, (WIDTH / 3, HEIGHT / 3))
        screen.blit(stext2, (WIDTH / 3, HEIGHT / 3 + 100))
        screen.blit(stext3, (WIDTH / 3, HEIGHT / 3 + 200))
    if gamestate == "end":
        text1 = font1.render("you died :(, press space to restart", 1, "black")
        screen.blit(text1, (WIDTH /3, HEIGHT /3 - 100))
   
            
    
    pygame.display.update()