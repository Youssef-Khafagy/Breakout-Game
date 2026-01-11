import pygame   
import sys      
import math    
from pygame import mixer  
pygame.init()  # start pygame

# Screen setup
screen = pygame.display.set_mode((800, 600))
buffer = pygame.Surface((800, 600))
pygame.display.set_caption('Breakout')

# Sound setup
mixer.init()
mixer.music.load('music.wav')
mixer.music.play()
bounce_sound = pygame.mixer.Sound('bounce.wav')
brick = pygame.mixer.Sound('brick.mp3')

# Game state
startscreen = True
gameOn = False

# Paddle variables
speed = 0
xpos = 350

# Fonts and text
font = pygame.font.SysFont('arial',50)
endgamefont = pygame.font.SysFont('arial', 70)
losegamefont = pygame.font.SysFont('arial', 70)
scoreremainder = "SCORE:"
liveremainder = "LIVES:"
startfont = "CLICK SPACE TO START"
font2 = pygame.font.SysFont('arial',100)
breakoutfont = "BREAKOUT"

# Score and lives
score = 0
life = 5

# Start screen
while startscreen == True:
    clickstart = font.render(str(startfont), True, (255, 5, 50))
    screen.blit(clickstart, (180, 600/2))
    breakout = font2.render(str(breakoutfont), True, (255, 255, 255))
    screen.blit(breakout, (180, 600/2-250))
    pygame.display.update()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                startscreen = False
                gameOn = True

# Brick creation
mylist=[]
for i in range(8):
    for j in range(10):
        mylist.append(pygame.Rect(80*j + 5,15*i + 80, 70, 12))

# Ball variables
xspeed = 2
yspeed = 2
rspeed = math.sqrt(xspeed**2+yspeed**2)
bx = 400
by = 300

# Clock for frame rate
clock = pygame.time.Clock()

# Main game loop
while gameOn == True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_RIGHT:
                speed += 5
            if e.key == pygame.K_LEFT:
                speed -= 5
        if e.type == pygame.KEYUP:
            if e.key == pygame.K_RIGHT:
                speed -= 5
            if e.key == pygame.K_LEFT:
                speed += 5
        direct2 = "stop"

    if score == 380:
        endgame = endgamefont.render("GAME OVER", True, (255, 255, 255))
        screen.blit(endgame, (800 / 2 - 200, 600 / 2 ))
        pygame.display.flip()
        pygame.time.wait(5000)
        pygame.quit()
        sys.exit()

    if life == -1:
        endgame = endgamefont.render("YOU LOSE", True, (255, 255, 255))
        screen.blit(endgame, (800 / 2 - 200, 600 / 2 ))
        pygame.display.flip()
        pygame.time.wait(5000)
        pygame.quit()
        sys.exit()

    # Drawing
    buffer.fill((0, 0, 0))
    paddle = pygame.draw.rect(buffer, (0, 0, 200), (xpos, 580, 100, 15))
    ball = pygame.draw.rect(buffer, (255, 100, 0), (bx, by, 15, 15))

    score_text = font.render(str(score), True, (200, 5, 50))
    buffer.blit(score_text, (170, 10))

    life_text = font.render(str(life), True, (200, 5, 50))
    buffer.blit(life_text, (770, 10))

    scoretext2 = font.render(str(scoreremainder), True, (200, 5, 50))
    buffer.blit(scoretext2, (0, 10))

    lifetext2 = font.render(str(liveremainder), True, (200, 5, 50))
    buffer.blit(lifetext2, (630, 10))

    # Draw bricks with different colors
    for i in range(80):
        if i <20:
            pygame.draw.rect(buffer, (255, 0, 0), mylist[i])
        elif i<40:
            pygame.draw.rect(buffer, (255, 165, 0), mylist[i])
        elif i<60:
            pygame.draw.rect(buffer, (0, 255, 0), mylist[i])
        else:
            pygame.draw.rect(buffer, (255, 255, 0), mylist[i])

    screen.blit(buffer, (0, 0))
    pygame.display.flip()

    # Paddle movement
    xpos += speed
    if xpos > 700:
        xpos = 700
    if xpos < 0:
        xpos = 0

    # Ball movement
    bx += xspeed
    by += yspeed

    if bx > 785 or bx < 0:
        xspeed *= -1
    if by < 0:
        yspeed *= -1
    if by > 600:
        pygame.time.wait(2000)
        by = 200
        bx = 400
        life -= 1

    # Paddle collision
    if ball.colliderect(paddle):
        xspeed = ((bx+7.5)-(xpos+50))/65*rspeed
        yspeed = math.sqrt(rspeed ** 2 - xspeed ** 2)*-1
        bounce_sound.play()

    # Brick collision
    for i in range(80):
        if ball.colliderect(mylist[i]):
            by += 10
            yspeed *= -1
            mylist[i] = pygame.Rect(80*i, -50 , 70, 15)
            brick.play()
            if i < 20:
                score += 10
            elif i < 40:
                score += 5
            elif i < 60:
                score += 3
            else:
                score += 1

    pygame.display.update()
    clock.tick(120)
