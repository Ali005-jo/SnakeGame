
import pygame as game
import random
game.init()

CELL_SIZE=20
WIDTH=600
HEIGHT=400
FPS=7

screen=game.display.set_mode((WIDTH,HEIGHT))
game.display.set_caption("Snake")
clock=game.time.Clock()

running=True

snake=[(100,100),(80,100),(60,100)]
dx=CELL_SIZE
dy=0
food=(300,200)
score=0
while running:
    for event in game.event.get():
        if event.type==game.QUIT:
            running=False
        elif event.type==game.KEYDOWN:
            if event.key==game.K_UP and dy==0:
                dx=0
                dy=-CELL_SIZE
            elif event.key==game.K_DOWN and dy==0:
                dx=0
                dy=CELL_SIZE
            elif event.key==game.K_LEFT and dx==0:
                dx=-CELL_SIZE
                dy=0
            elif event.key==game.K_RIGHT and dx==0:
                dx=CELL_SIZE
                dy=0
    newX=snake[0][0]+dx
    newY=snake[0][1]+dy
    snake.insert(0,(newX,newY))
    if (newX,newY)==food:
        score+=1
        game.display.set_caption(f"Snake - Score: {score}")
        food=(random.randrange(0,WIDTH,CELL_SIZE),random.randrange(0,HEIGHT,CELL_SIZE))
    else:
         snake.pop()

    if newX<0 or newX>=WIDTH or newY<0 or newY>=HEIGHT:
        print("Game Over! Score:",score)
        running=False
    elif (newX,newY) in snake[1:]:
        print("Game Over! Score:",score)
        running=False
    screen.fill((0,0,0))
    for x in range(0,WIDTH,CELL_SIZE):
        game.draw.line(screen,(30,30,30),(x,0),(x,HEIGHT))
    for y in range(0,HEIGHT,CELL_SIZE):
        game.draw.line(screen,(30,30,30),(0,y),(WIDTH,y))

    game.draw.rect(screen,(255,0,0),(food[0],food[1],CELL_SIZE,CELL_SIZE))
    for segment in snake:
        game.draw.rect(screen,(0,255,0),(segment[0],segment[1],CELL_SIZE-1,CELL_SIZE-1))


    game.display.flip()
    clock.tick(FPS)

game.quit()
