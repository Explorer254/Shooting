import pgzrun, random
WIDTH,HEIGHT=1000,800
spider_man=Actor("bee.png")
spider_man.pos=random.randint(0, 1000),random.randint(0,800)
message="Shoot Spider-Man"
def draw():
    screen.fill("Blue")   
    spider_man.draw()
    screen.draw.text(message,(50,50))
def on_mouse_down(pos):
    global message
    print(pos)
    if spider_man.collidepoint(pos):    
        message="Great Job!"
    else:
        message="Oops! You missed it. Try Again!"
    spider_man.pos=random.randint(0,1000),random.randint(0,800)

pgzrun.go()
