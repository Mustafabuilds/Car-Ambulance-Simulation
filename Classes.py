import random
import pygame

from Constants import CARSPEED,INFLATE,INFLATE_DIAGNOL,GHOST_TIME
from Functions import BFS, Random_Destinations_Entrances, Random_Spawn,Astar,Intersection_collide,Intersection_allow
from Graph import Angles, Car_Textures, Edges,Destinations,Diagnols,Intersection_Rects


class Cars:
    def __init__(self):
        self.Start=Random_Spawn()
        self.Goal=Random_Destinations_Entrances(self.Start)
        self.Path=BFS(self.Start,self.Goal)
        self.Current_Edge=f"{self.Path[0]}->{self.Path[1]}"
        self.i=0 #This basically store which edge car is on ,i and i+1
        self.Location=Edges[self.Current_Edge][2]
        self.Texture=random.choice(Car_Textures)
        self.Rotated_Texture=pygame.transform.rotate(self.Texture,Angles[Edges[self.Current_Edge][0]])
        self.Rect=self.Rotated_Texture.get_rect()
        self.Rect.center=(self.Location[0],self.Location[1])
        self.ReachedLocation=False
        self.ditch=False
        self.Just_Spawn=True
        self.Old_Location=self.Location
        if self.Current_Edge in Diagnols:
             self.Rect=self.Rect.inflate(INFLATE_DIAGNOL)
        else:
             self.Rect=self.Rect.inflate(INFLATE)
        self.prev=[self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center]
        self.Ghost_Time=0
    def Stuck_Ghost(self,dt):
         if self.Location==self.Old_Location:
              self.Ghost_Time=self.Ghost_Time+dt/1000
         if self.Ghost_Time>=GHOST_TIME:
              self.ditch=True
    def Update_Edge(self):
        if self.i==len(self.Path)-2:
            self.ReachedLocation=True
        else:
            self.prev=[self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center]
            self.i=self.i+1
            self.Current_Edge=f"{self.Path[self.i]}->{self.Path[self.i+1]}"
            self.Location=Edges[self.Current_Edge][2]
            self.Rotated_Texture=pygame.transform.rotate(self.Texture,Angles[Edges[self.Current_Edge][0]])
            self.Rect=self.Rotated_Texture.get_rect()
            self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
    def Update_Location(self,dt,Vehicles_List):
        Old_Edge=self.Current_Edge
        dx=(self.Location[0]+(Edges[self.Current_Edge][1][0]*(CARSPEED*dt)))
        dy=(self.Location[1]+(Edges[self.Current_Edge][1][1]*(CARSPEED*dt)))
        self.Old_Location=self.Location
        self.Location=(dx,dy)
        self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
        Temp=Intersection_collide(self.Rect)
        if Temp[0]:
             if not Intersection_allow(self,Vehicles_List,Temp[1],Temp[2]):
                  self.Location=self.Old_Location
                  self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
                  return
        if self.Collision(Vehicles_List):
             if self.Just_Spawn:
                  self.ditch=True
             else:
                  self.Location=self.Old_Location
                  self.Rect.center=(round(self.Location[0]),round(self.Location[1]))
                  return
        self.EdgeCheck()
        if self.Current_Edge != Old_Edge:
            self.InflateRect()
        if self.Collision(Vehicles_List):
             self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center=self.prev
    def Collision(self,Vehicles_List):
         for vehicle in Vehicles_List:
              if self is vehicle:
                 continue
              if self.Rect.colliderect(vehicle.Rect):
                   return True
         return False
    def Draw(self,screen):# Texture places its top left at the rect top left in blit(Texture,rect),so becuz smaller rect have same center
        self.Just_Spawn=False# we make a new rect and have that rect center at our smaller/inflated rect center
        screen.blit(self.Rotated_Texture,self.Rotated_Texture.get_rect(center=self.Rect.center))
    def Reached(self):
        return self.ReachedLocation
    def EdgeCheck(self):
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
    def DrawRect(self,screen):
         pygame.draw.rect(screen,(0,255,0),self.Rect,2)
    def InflateRect(self):
         if self.Current_Edge in Diagnols:
            self.Rect=self.Rect.inflate(INFLATE_DIAGNOL)
         else:
            self.Rect=self.Rect.inflate(INFLATE)
         
    # basically the origion of rect is indeed top left of itself but rect.center makes necessary calculations
    #  to make sure that the rect would be in a way that the central point of rect is at those coordinates

class Ambulance:
    def __init__(self,CarsList):
        self.Start = Random_Spawn()
        self.Goal = "H1"  
        self.Path = Astar(self.Start, self.Goal,CarsList)
        self.i = 0
        self.Current_Edge = f"{self.Path[0]}->{self.Path[1]}"
        self.Location = Edges[self.Current_Edge][2]
        self.Texture = [pygame.image.load("Textures/ambulance1.png").convert_alpha(),
                        pygame.image.load("Textures/ambulance2.png").convert_alpha()]
        self.Texture_Number=0
        self.Clock=pygame.time.Clock()
        self.Current_Time=0
        self.Rotated_Texture = pygame.transform.rotate(self.Texture[self.Texture_Number], Angles[Edges[self.Current_Edge][0]])
        self.Rect = self.Rotated_Texture.get_rect()
        self.Rect.center = (self.Location[0], self.Location[1])
        self.ReachedLocation = False
        self.ditch = False
        self.Just_Spawn = True
        self.Old_Location = self.Location
        if self.Current_Edge in Diagnols:
            self.Rect = self.Rect.inflate(INFLATE_DIAGNOL)
        else:
            self.Rect = self.Rect.inflate(INFLATE)
        self.prev = [self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center]
    def Update_Edge(self):
        if self.i == len(self.Path) - 2:
            self.ReachedLocation = True
        else:
            self.prev = [self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center]
            self.i = self.i + 1
            self.Current_Edge = f"{self.Path[self.i]}->{self.Path[self.i + 1]}"
            self.Location = Edges[self.Current_Edge][2]
            self.Rotated_Texture = pygame.transform.rotate(self.Texture[self.Texture_Number], Angles[Edges[self.Current_Edge][0]])
            self.Rect = self.Rotated_Texture.get_rect()
            self.Rect.center = (round(self.Location[0]), round(self.Location[1]))
    def Update_Location(self, dt, Vehicles_List):
        if self.ReachedLocation:
            return
        Old_Edge = self.Current_Edge
        dx = self.Location[0] + (Edges[self.Current_Edge][1][0] * (CARSPEED * dt))
        dy = self.Location[1] + (Edges[self.Current_Edge][1][1] * (CARSPEED * dt))
        self.Old_Location = self.Location
        self.Location = (dx, dy)
        self.Rect.center = (round(self.Location[0]), round(self.Location[1]))
        Temp = Intersection_collide(self.Rect)
        if Temp[0]:
            if not Intersection_allow(self, Vehicles_List, Temp[1],Temp[2]):
                self.Location = self.Old_Location
                self.Rect.center = (round(self.Location[0]), round(self.Location[1]))
                return
        if self.Collision(Vehicles_List):
            if self.Just_Spawn:
                self.ditch = True
            else:
                self.Location = self.Old_Location
                self.Rect.center = (round(self.Location[0]), round(self.Location[1]))
                return
        self.EdgeCheck()
        if self.Current_Edge != Old_Edge:
            self.InflateRect()
        if self.Collision(Vehicles_List):
            self.i,self.Current_Edge,self.Location,self.Rotated_Texture,self.Rect,self.Rect.center = self.prev
    def Collision(self, Vehicles_List):
        for vehicle in Vehicles_List:
            if self is vehicle:
                continue
            if self.Rect.colliderect(vehicle.Rect):
                return True
        return False
    def Draw(self, screen):
        self.Just_Spawn = False
        self.Current_Time=self.Current_Time+self.Clock.tick()
        if self.Current_Time>=500:
             self.Current_Time=0
             self.Texture_Number=(self.Texture_Number+1)%2
             self.Rotated_Texture = pygame.transform.rotate(self.Texture[self.Texture_Number], Angles[Edges[self.Current_Edge][0]])
        screen.blit(self.Rotated_Texture,self.Rotated_Texture.get_rect(center=self.Rect.center))
    def Reached(self):
        return self.ReachedLocation
    def EdgeCheck(self):
        if Edges[self.Current_Edge][0] == "up":
            if self.Location[1] <= Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "down":
            if self.Location[1] >= Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "right":
            if self.Location[0] >= Edges[self.Current_Edge][3][0]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "left":
            if self.Location[0] <= Edges[self.Current_Edge][3][0]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "up_left":
            if self.Location[0] <= Edges[self.Current_Edge][3][0] and self.Location[1] <= Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "up_right":
            if self.Location[0] >= Edges[self.Current_Edge][3][0] and self.Location[1] <= Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "down_left":
            if self.Location[0] <= Edges[self.Current_Edge][3][0] and self.Location[1] >= Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
        elif Edges[self.Current_Edge][0] == "down_right":
            if self.Location[0] >= Edges[self.Current_Edge][3][0] and self.Location[1] >= Edges[self.Current_Edge][3][1]:
                self.Update_Edge()
    def DrawRect(self,screen):
             pygame.draw.rect(screen,(0,255,0),self.Rect,2)
    def InflateRect(self):
        if self.Current_Edge in Diagnols:
            self.Rect = self.Rect.inflate(INFLATE_DIAGNOL)
        else:
            self.Rect = self.Rect.inflate(INFLATE)