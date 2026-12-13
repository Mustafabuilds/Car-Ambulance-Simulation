import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"]="1"
import pygame
import random
from collections import deque

pygame.init()
screen=pygame.display.set_mode((867,650))
from Graph import Nodes,Entrances,Destinations,Angles,Edges,Neighbors,Car_Textures
from Functions import BFS,Random_Destinations_Entrances,Random_Spawn,Generate_Path,Diagonal
from Classes import Cars
from Constants import FRAME_CHANGE_MS, CARSPEED, CAR_SPAWN_TIMER,INFLATE_TUPLE,INFLATE_TUPLE_DIAGNOL

Graph_Frame=pygame.image.load("Graph_Frame/Graph_frame.png").convert_alpha()
Frames=[]
for i in range(1,25,1):
    Frames.append(pygame.image.load(f"Frames/frame_{i:02d}.png").convert())

Frame_CurrentMS=0
Frame_Number=1
Graph_Frame_ON=False
running=True
clock=pygame.time.Clock()
dt=0
Car_SpawnTime_Current=0
CarsList=[]
CarsDrawnInfo=[]
for i in range(random.randint(1,5)):
    CarsList.append(Cars())
while running:
    CarsDrawnInfo=[]#  emptying it for new frame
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
    # Drawing Frames and Graph_Frame
    Frame_CurrentMS+=dt
    if Frame_CurrentMS>=FRAME_CHANGE_MS:
        Frame_CurrentMS=0
        Frame_Number=(Frame_Number+1)%24
    screen.blit(Frames[Frame_Number],(0,0))
    if(Graph_Frame_ON):
        screen.blit(Graph_Frame,(0,0))
    # Drawing Cars
    Car_SpawnTime_Current=Car_SpawnTime_Current+dt/1000
    if Car_SpawnTime_Current>=CAR_SPAWN_TIMER:
        Car_SpawnTime_Current=0
        for i in range(0,random.randint(0,1)):
                CarsList.append(Cars())
    for i in range(0,len(CarsList)):
        CarsDrawnInfo=[]
        for car in CarsList:
            if Diagonal(car.Rect.x,car.Rect.y):
                CarsDrawnInfo.append(car.Rect.inflate(INFLATE_TUPLE_DIAGNOL))
            else:    
                 CarsDrawnInfo.append(car.Rect.inflate(INFLATE_TUPLE))
        CarsList[i].Update_Location(dt,CarsDrawnInfo,i)
        CarsList[i].Draw(screen)
    # "Destroying" reached Cars
    for i in range(len(CarsList)-1,-1,-1):
        if(CarsList[i].Reached()):
            CarsList.pop(i)
    # Drawing rect/borders of Cars
    if(Graph_Frame_ON):
        for car in CarsList:
            if Diagonal(car.Rect.centerx,car.Rect.centery):
                pygame.draw.rect(screen, (0, 255, 0), car.Rect.inflate(INFLATE_TUPLE_DIAGNOL), 1)
            else:     
                 pygame.draw.rect(screen, (0, 255, 0), car.Rect.inflate(INFLATE_TUPLE), 1)
    pygame.display.flip()
pygame.quit()