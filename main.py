import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"]="1"
import pygame
import random
from collections import deque

pygame.init()
screen=pygame.display.set_mode((867,650))
from Graph import Nodes,Entrances,Destinations,Angles,Edges,Neighbors,Car_Textures,Intersection_Rects,Guard_Rects
from Functions import BFS,Random_Destinations_Entrances,Random_Spawn,Generate_Path
from Classes import Cars,Ambulance
from Constants import FRAME_CHANGE_MS, CARSPEED, CAR_SPAWN_TIMER

Graph_Frame=pygame.image.load("Graph_Frame/Graph_frame.png").convert_alpha()
Frames=[]
for i in range(1,25,1):
    Frames.append(pygame.image.load(f"Frames/frame_{i:02d}.png").convert())

Ambulance_yes=False
ambulance=None
Frame_CurrentMS=0
Frame_Number=1
Graph_Frame_ON=False
running=True
Vehicle_list=[]
clock=pygame.time.Clock()
dt=0
Car_SpawnTime_Current=0
CarsList=[]
j=0#j will be used in indexing in VehicleList for when Ambulance is included or not 
for i in range(random.randint(1,5)):
    CarsList.append(Cars())
while running:
    Vehicle_list=[] # Emptying it
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_g:
                if Graph_Frame_ON:
                    Graph_Frame_ON=False
                else:
                    Graph_Frame_ON=True
    dt=clock.tick(60)
    # Ambulance Spawn
    if pygame.key.get_pressed()[pygame.K_a]:
        Ambulance_yes=True
    if Ambulance_yes:
        j=1
        if ambulance is None:
             ambulance=Ambulance(CarsList)
        Vehicle_list.append(ambulance)
    else:
        j=0
    # Cars Calculations
    Car_SpawnTime_Current=Car_SpawnTime_Current+dt/1000
    if Car_SpawnTime_Current>=CAR_SPAWN_TIMER:
        Car_SpawnTime_Current=0
        for i in range(0,random.randint(0,1)):
                CarsList.append(Cars())
    # Vehicle Calculations
    for car in CarsList:
        Vehicle_list.append(car)
    # Drawing Frames and Graph_Frame
    Frame_CurrentMS+=dt
    if Frame_CurrentMS>=FRAME_CHANGE_MS:
        Frame_CurrentMS=0
        Frame_Number=(Frame_Number+1)%24
    screen.blit(Frames[Frame_Number],(0,0))
    if(Graph_Frame_ON):
        screen.blit(Graph_Frame,(0,0))
    # Drawing Cars
    for i in range(len(CarsList)-1,-1,-1):
        CarsList[i].Update_Location(dt,Vehicle_list)
        CarsList[i].Stuck_Ghost(dt)
        if CarsList[i].ditch:
            CarsList.pop(i)
            Vehicle_list.pop(i+j)
            continue
        CarsList[i].Draw(screen)
    # "Destroying" reached Cars
    for i in range(len(CarsList)-1,-1,-1):
        if CarsList[i].Reached():
            CarsList.pop(i)
    # Drawing and "Destroying" Ambulance
    if Ambulance_yes==True:
        ambulance.Update_Location(dt,Vehicle_list)
        if ambulance.ditch or ambulance.Reached():
            Ambulance_yes=False
            ambulance=None
        else:
             ambulance.Draw(screen)
    if Graph_Frame_ON:
        for vehicle in Vehicle_list:
            vehicle.DrawRect(screen)
        for Rect in Intersection_Rects.values():
            pygame.draw.rect(screen,(255,0,0),Rect,2)
        for Rect in Guard_Rects.values():
            pygame.draw.rect(screen,(255,0,0),Rect,2)
    pygame.display.flip()
pygame.quit()