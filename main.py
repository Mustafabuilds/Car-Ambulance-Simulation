import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"]="1"
import pygame
import random
from collections import deque

from Graph import Nodes,Entrances,Destinations,Angles,Edges,Neighbors,Car_Names
from Functions import BFS,Random_Destinations_Entrances,Random_Spawn,Generate_Path
pygame.init()
screen=pygame.display.set_mode((867,650))
Graph_Frame=pygame.image.load("Graph_Frame/Graph_frame.png").convert_alpha()
Frames=[]
for i in range(1,25,1):
    Frames.append(pygame.image.load(f"Frames/frame_{i:02d}.png").convert())
running=True
clock=pygame.time.Clock()
dt=0
# constants start
FRAME_CHANGE_MS=100
CARSPEED=4
# constants end
# Functions start
# Destionas&Entrances are Dict , and .values() return a object and list() convert it into list ,choice() requires a sequence like list or tuple        
# Functions end
# Cars Start
class Cars:
    def __init__(self):
        self.Start=Random_Spawn()
        self.Goal=Random_Destinations_Entrances(self.Start)
        self.Path=BFS(self.Start,self.Goal)
        self.Current_Edge=f"{self.Path[0]}->{self.Path[1]}"
        self.i=0 #This basically store which edge car is on ,i and i+1
        self.CarName=random.choice(Car_Names) 
    # def Location():
    #     x=0
    #     y=0
    #     return (x,y)
    # def Draw(screen):
    #     screen.blit(self.Car_Sprite,Location())
# Cars end
Frame_CurrentMS=0
Frame_Number=1
Graph_Frame_ON=False
while running:
    temp_position=pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_g:
                if Graph_Frame_ON:
                    Graph_Frame_ON=False
                else:
                    Graph_Frame_ON=True
        elif event.type==pygame.MOUSEBUTTONDOWN:
            print(temp_position[0]," ",temp_position[1])
    dt=clock.tick(60)
    Frame_CurrentMS+=dt
    if Frame_CurrentMS>=FRAME_CHANGE_MS:
        Frame_CurrentMS=0
        Frame_Number=(Frame_Number+1)%24
    screen.blit(Frames[Frame_Number],(0,0))
    if(Graph_Frame_ON):
        screen.blit(Graph_Frame,(0,0))
    pygame.display.flip()
pygame.quit()