from collections import deque
import random
from queue import PriorityQueue

from Graph import Destinations,Entrances,Neighbors,Edges,Heuristic,Neighbors_g,Intersection_Rects,Guard_Rects


def Random_Destinations_Entrances(Spawned_Entrance):
    while True:
         D=random.choice(list(Destinations.keys()))
         if D!="H1":
            break
    while True:
        E=random.choice(list(Entrances.keys()))
        if E!=Spawned_Entrance:
            break
    return random.choice((D,E))
def Random_Spawn():
    return random.choice(list(Entrances.keys()))
def Generate_Path(Came_From,Start,Goal):
    Reverse_Path=[]
    Node=Goal
    while True:
        Reverse_Path.append(Node)
        Node=Came_From[Node]
        if Node==Start:
            Reverse_Path.append(Node)
            break
    Path=[]
    for i in range(len(Reverse_Path)-1,-1,-1):
        Path.append(Reverse_Path[i])
    return Path
def BFS(Start,Goal): #Returns a path
    Visited={Start:False,}#We dont care about the value part at all,we are only using dict for its fast lookup speed
    Came_From={}
    queue=deque()
    queue.append(Start)
    while True:
        Node=queue.popleft()
        if Node==Goal:
            break
        Node_Neighbors=list(Neighbors_g[Node])
        random.shuffle(Node_Neighbors)#The shuffle is there so if two paths have same distance,The choice would be inbetween them
        for i in range(len(Node_Neighbors)):
            if Node_Neighbors[i] not in Visited:
                queue.append(Node_Neighbors[i])
                Came_From[Node_Neighbors[i]]=Node
                Visited[Node_Neighbors[i]]=True #The value doesnt matter as discussed earlier
    return Generate_Path(Came_From,Start,Goal)
def Traffic(Edge,CarsList):
    No_Of_Cars=0
    for car in CarsList:
        if Edge==f"{car.Path[car.i]}->{car.Path[car.i+1]}" :
            No_Of_Cars=No_Of_Cars+1
    return No_Of_Cars
def Astar(Start,Goal,CarsList):
    Came_From={}
    Visited=[]
    p_queue=PriorityQueue()
    p_queue.put((0,Start,0,0))# [0] is f,[1] is Node,[2] is g of its previous node,[3] is h
    h=0 #h=h_distance+h_traffic and we assume h_traffic to be zero so that heuristic never crosses the actual value
    All_g={}#will be used when we find two paths to the same node,so we will compare which one has better g 
    while True:
        Node=p_queue.get()
        prev_g=Node[2]
        Visited.append(Node[1])
        if Node[1]==Goal:
            return Generate_Path(Came_From,Start,Goal)
        
        Additional_g_traffic=0
        Additional_g_distance=0
        if Node[1]!=Start:
            Additional_g_distance=Neighbors_g[Came_From[Node[1]]][Node[1]]
            Additional_g_traffic=Traffic(f"{Came_From[Node[1]]}->{Node[1]}",CarsList)*20# This 20 is a multipler to give some weight to traffic
        g=prev_g+Additional_g_traffic+Additional_g_distance

        for node in Neighbors[Node[1]]:
            if node in Visited:
                continue
            if node in Came_From.keys():
                if All_g[node]+Neighbors_g[Came_From[node]][node]<g+Neighbors_g[Node[1]][node]:#Not accounting traffic here,sane reason as before
                    continue
            h=Heuristic[node]
            All_g[node]=g
            p_queue.put((g+h,node,g,h))# This g is the g of the node which discovered this node
            Came_From[node]=Node[1]
def Intersection_collide(Car_Rect):
    for i in Intersection_Rects.keys():
        if Car_Rect.colliderect(Intersection_Rects[i]):
            if i=="J":
                if Car_Rect.colliderect(Guard_Rects["I_right"]):
                    return (True,"I_right","Intersection Guard")        
            return (True,i,"Intersection")
    for i in Guard_Rects.keys():
        if Car_Rect.colliderect(Guard_Rects[i]):
            return (True,i,"Intersection Guard")
    return (False,0)
def Intersection_allow(Current_Car,VehicleList,i,Which_one):
    if Which_one=="Intersection":
        if i=="I":
            for car in VehicleList:
                if car.Rect.colliderect(Intersection_Rects["I"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["I_down"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["I_right"]):
                    if car==Current_Car:
                        continue
                    return False
        elif i=="L":
            for car in VehicleList:
                if car.Rect.colliderect(Intersection_Rects["L"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["L_up"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["L_right"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["L_right_down"]):
                    if car==Current_Car:
                        continue
                    return False
        else:   
             for car in VehicleList:
                 if car.Rect.colliderect(Intersection_Rects[i]):
                     if car==Current_Car:
                         continue
                     return False
    elif Which_one=="Intersection Guard":
        if i=="I_down" or i=="I_right":
             for car in VehicleList:
                if car.Rect.colliderect(Intersection_Rects["I"]):
                     if car==Current_Car:
                        continue
                     return False
             for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["I_down"]):
                     if car==Current_Car:
                        continue
                     return False
             for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["I_right"]):
                    if car==Current_Car:
                        continue
                    return False
        elif i=="L_up" or i=="L_right" or "L_right_down":
            for car in VehicleList:
                if car.Rect.colliderect(Intersection_Rects["L"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["L_up"]):
                    if car==Current_Car:
                      continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["L_right"]):
                    if car==Current_Car:
                        continue
                    return False
            for car in VehicleList:
                if car.Rect.colliderect(Guard_Rects["L_right_down"]):
                    if car==Current_Car:
                        continue
                    return False
    return True