from collections import deque
import random

from Graph import Destinations,Entrances,Neighbors,Edges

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
        Node_Neighbors=list(Neighbors[Node])
        random.shuffle(Node_Neighbors)#The shuffle is there so if two paths have same distance,The choice would be inbetween them
        for i in range(len(Node_Neighbors)):
            if Node_Neighbors[i] not in Visited:
                queue.append(Node_Neighbors[i])
                Came_From[Node_Neighbors[i]]=Node
                Visited[Node_Neighbors[i]]=True #The value doesnt matter as discussed earlier
    return Generate_Path(Came_From,Start,Goal)
def Diagonal(x, y): 
    return False    

