Controls:
-Press G to see Graph 
-Press A to spawn ambulance(press again if it doesnt)
-You can change Car spawn rate via the "Constants.py" file


Description:
This is a simulation of a zoomed in frame of a city 
Cars and Ambulance enter through one of the En(E1-E13),not to be confused with "E" Intersection
Cars end at one of the Fn(F1-F8) or they exit through one of the En(E1-E13),again not to be confused with the intersections "F" and "E"
Ambulance end at H1(Hospital)
Cars use BFS and Ambulance A star algorithm to find the path to their destination
Reason Ambulance may not spawn is because of the road being busy at that instant which the ambulance chose to spawn on
