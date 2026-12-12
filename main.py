import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"]="1"
import pygame
import random
from collections import deque

pygame.init()
screen=pygame.display.set_mode((867,650))
from Graph import Nodes,Entrances,Destinations,Angles,Edges,Neighbors,Car_Textures
from Functions import BFS,Random_Destinations_Entrances,Random_Spawn,Generate_Path

Graph_Frame=pygame.image.load("Graph_Frame/Graph_frame.png").convert_alpha()
Frames=[]
for i in range(1,25,1):
    Frames.append(pygame.image.load(f"Frames/frame_{i:02d}.png").convert())

# Constants start
FRAME_CHANGE_MS=100
CARSPEED=0.05
CAR_SPAWN_TIMER=0.3
# This is the size of Ambulance,The largest vehicle and will be used for collision detection
BOUNDARY_X=17
BOUNDARY_Y=34
# Constants end

# Cars Start
class Cars:
    def __init__(self):
        self.Start=Random_Spawn()
        self.Goal=Random_Destinations_Entrances(self.Start)
        self.Path=BFS(self.Start,self.Goal)
        self.Current_Edge=f"{self.Path[0]}->{self.Path[1]}"
        self.i=0 #This basically store which edge car is on ,i and i+1
        self.Texture=random.choice(Car_Textures)
        self.Rotated_Texture=pygame.transform.rotate(self.Texture,Angles[Edges[self.Current_Edge][0]])
        self.Rect=self.Rotated_Texture.get_rect()
        self.Location=Edges[self.Current_Edge][2]
        self.Rect.center=(self.Location[0],self.Location[1])
        self.ReachedLocation=False
    def Collision(self,x,y,CarsDrawnCoords):
        for i in range(len(CarsDrawnCoords)):
             if(not(abs(CarsDrawnCoords[i][0]-x)>=BOUNDARY_X or abs(CarsDrawnCoords[i][1]-y)>=BOUNDARY_Y)):
                  return True 
        return False
    def Update_Edge(self):
        if self.i==len(self.Path)-2:
            self.ReachedLocation=True
        else:
            self.i=self.i+1
            self.Current_Edge=f"{self.Path[self.i]}->{self.Path[self.i+1]}"
            self.Location=Edges[self.Current_Edge][2]
            self.Rotated_Texture=pygame.transform.rotate(self.Texture,Angles[Edges[self.Current_Edge][0]])
            self.Rect=self.Rotated_Texture.get_rect()
            self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
    def Update_Location(self,dt,CarsDrawnCords):
        dx=(self.Location[0]+(Edges[self.Current_Edge][1][0]*(CARSPEED*dt)))
        dy=(self.Location[1]+(Edges[self.Current_Edge][1][1]*(CARSPEED*dt)))
        if self.Collision(dx,dy,CarsDrawnCords):
            return
        self.Location=(dx,dy)
        self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
        if Edges[self.Current_Edge][0]=="up":
            if self.Location[1]<=Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="down":
            if self.Location[1]>=Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="right":
            if self.Location[0]>=Edges[self.Current_Edge][3][0]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="left":
            if self.Location[0]<=Edges[self.Current_Edge][3][0]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="up_left":
                    if self.Location[0]<=Edges[self.Current_Edge][3][0] and self.Location[1]<=Edges[self.Current_Edge][3][1]:
                        self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="up_right":
                    if self.Location[0]>=Edges[self.Current_Edge][3][0] and self.Location[1]<=Edges[self.Current_Edge][3][1]:
                        self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="down_left":
                    if self.Location[0]<=Edges[self.Current_Edge][3][0] and self.Location[1]>=Edges[self.Current_Edge][3][1]:
                        self.Update_Edge()
        elif Edges[self.Current_Edge][0]=="down_right":
                    if self.Location[0]>=Edges[self.Current_Edge][3][0] and self.Location[1]>=Edges[self.Current_Edge][3][1]:
                        self.Update_Edge()
    def Draw(self,screen):
        screen.blit(self.Rotated_Texture,self.Rect)
        return self.Location
    def Reached(self):
        return self.ReachedLocation
    # basically the origion of rect is indeed top left of itself but rect.center makes necessary calculations
    #  to make sure that the rect would be in a way that the central point of rect is at those coordinates
# Cars end
Frame_CurrentMS=0
Frame_Number=1
Graph_Frame_ON=False
running=True
clock=pygame.time.Clock()
dt=0
Car_SpawnTime_Current=0
CarsList=[]
CarsDrawnCords=[]
for i in range(random.randint(1,5)):
    CarsList.append(Cars())
while running:
    CarsDrawnCords=[]#  emptying it for new frame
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
        CarsList[i].Update_Location(dt,CarsDrawnCords)
        CarsDrawnCords.append(CarsList[i].Draw(screen))
    # "Destroying" reached Cars
    for i in range(len(CarsList)-1,-1,-1):
        if(CarsList[i].Reached()):
            CarsList.pop(i)
    pygame.display.flip()
pygame.quit()