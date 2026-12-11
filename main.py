import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"]="1"
import pygame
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
# constants end
# Coordinates start
Nodes={}
Entrances={}
Destinations={}
Ambulance_Destination=()
# Coordinates end
Frame_CurrentMS=0
Frame_Number=1
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    dt=clock.tick(60)
    Frame_CurrentMS+=dt
    if Frame_CurrentMS>=FRAME_CHANGE_MS:
        Frame_CurrentMS=0
        Frame_Number=(Frame_Number+1)%24
    screen.blit(Frames[Frame_Number],(0,0))
    if(pygame.key.get_pressed()[pygame.K_g]):
        screen.blit(Graph_Frame,(0,0))
    pygame.display.flip()
pygame.quit()