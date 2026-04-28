import pgzrun
import random
WIDTH=500
HEIGHT=500
small=Actor("small")
small.pos=200,200
message=""
def draw():
    screen.fill("LightGoldenrod")
    small.draw()
    screen.draw.text(message,center=(400,10),fontsize=30)

def on_mouse_down (pos):
   global message
   if small.collidepoint(pos):
       message="good shoot"
       small.x=random.randint(0,500) 
       small.y=random.randint(0,500)
   else:
       message="bad shoot"   



pgzrun.go()
