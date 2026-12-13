import random
import pygame

from Constants import CARSPEED,INFLATE_TUPLE,INFLATE_TUPLE_DIAGNOL
from Functions import BFS, Random_Destinations_Entrances, Random_Spawn,Diagonal
from Graph import Angles, Car_Textures, Edges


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
        self.prev=None
        self.index=None
    def Collision(self,CarsDrawnInfo):
        for i in range(len(CarsDrawnInfo)):
             if i==self.index:
                  continue
             if(Diagonal(self.Location[0],self.Location[1])):
                  if self.Rect.inflate(INFLATE_TUPLE_DIAGNOL).colliderect(CarsDrawnInfo[i]):
                    return True
             else:
                 if self.Rect.inflate(INFLATE_TUPLE).colliderect(CarsDrawnInfo[i]):
                     return True
        return False
    def Update_Edge(self):
        if self.i==len(self.Path)-2:
            self.ReachedLocation=True
        else:
            self.prev=(self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center)
            self.i=self.i+1
            self.Current_Edge=f"{self.Path[self.i]}->{self.Path[self.i+1]}"
            self.Location=Edges[self.Current_Edge][2]
            self.Rotated_Texture=pygame.transform.rotate(self.Texture,Angles[Edges[self.Current_Edge][0]])
            self.Rect=self.Rotated_Texture.get_rect()
            self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
    def Update_Location(self,dt,CarsDrawnInfo,idx):
        self.index=idx
        Old_Location=self.Location
        dx=(self.Location[0]+(Edges[self.Current_Edge][1][0]*(CARSPEED*dt)))
        dy=(self.Location[1]+(Edges[self.Current_Edge][1][1]*(CARSPEED*dt)))
        self.Location=(dx,dy)
        self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
        if self.Collision(CarsDrawnInfo):
            self.Location=Old_Location
            self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
            return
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
        if self.Collision(CarsDrawnInfo):
             if self.prev is not None:
                 self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center=self.prev
    def Draw(self,screen):
        screen.blit(self.Rotated_Texture,self.Rect)
    def Reached(self):
        return self.ReachedLocation
    # basically the origion of rect is indeed top left of itself but rect.center makes necessary calculations
    #  to make sure that the rect would be in a way that the central point of rect is at those coordinates
