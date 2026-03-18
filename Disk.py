'''
These are implementations of different disk scheduling algorithms
in python. They were written using a more algorithmic approach
rather than using the various list functions that are available
in python. 

Usage: python DiskScheduler.py <initial cylinder position>

i.e.
python DiskScheduler.py 2150
'''
import sys

import pdb

LEFT = "LEFT"
RIGHT = "RIGHT"

LOWER_CYLINDER = 0
UPPER_CYLINDER = 4999

'''
SSTF algorithm
'''
def SSTF(requests, initialPosition):
    position = initialPosition
    movement = 0
    local_requests = list(requests) 
   
    while local_requests:
        # Make a list for the distances from position to each point
        relative_requests = [abs(position - i) for i in local_requests]
        
        # Find the index in that list of the minimum distance point and move that amount
        index = relative_requests.index(min(relative_requests))
        movement += relative_requests[index]

        # Since lists are parallel, update position and remove point from local
        position = local_requests[index]
        local_requests.pop(index)
        print ("Servicing " + str(position))
        
    return movement

'''        
FCFS algorithm
'''
def FCFS(requests, initialPosition):
    position = initialPosition
    movement = 0
   
    for x in range(len(requests)):
        movement += abs(position - requests[x])
        position = requests[x]
        print ("Servicing " + str(position))
        
    return movement

''' 
SCAN algorithm
'''
def SCAN(requests, initialPosition):
    direction = RIGHT
    localRequests = list(requests)
    position = initialPosition
    movement = 0

    while localRequests:
        #pdb.set_trace() 
        if position in localRequests:
            print ("Servicing " + str(position))
            localRequests.remove(position)

            if not localRequests:
                break

        if direction == LEFT and position > LOWER_CYLINDER:
            position -= 1
        if direction == RIGHT and position < UPPER_CYLINDER:
            position += 1

        movement += 1

        if position == 0:
            direction = RIGHT
        if position == UPPER_CYLINDER:
            direction = LEFT

    return movement


'''
C-SCAN algorithm
'''
def C_SCAN(requests, initialPosition):
    direction = RIGHT
    localRequests = list(requests)
    position = initialPosition
    movement = 0

    while localRequests:
        #pdb.set_trace() 
        if position in localRequests:
            print ("Servicing " + str(position))
            localRequests.remove(position)

            if not localRequests:
                break

        position += 1
        movement += 1

        # Scan to the right until end of cylinder, then return to 0
        if position == UPPER_CYLINDER:
            position = 0

    return movement

'''
LOOK algorithm
'''
def LOOK(requests, initialPosition):
    localRequests = list(requests)
    position = initialPosition
    movement = 0

    # Set bounds for scan, default to right movement unless past upper bound
    maxPos = max(localRequests)
    minPos = min(localRequests)

    if (position >= maxPos): direction = LEFT
    else: direction = RIGHT

    while localRequests:
        #pdb.set_trace() 
        if position in localRequests:
            print ("Servicing " + str(position))
            localRequests.remove(position)

            if not localRequests:
                break

        # Only move if within bounds
        if direction == LEFT and position > minPos:
            position -= 1
            movement += 1
        if direction == RIGHT and position < maxPos:
            position += 1
            movement += 1

        # Otherwise turn around
        if position == minPos:
            direction = RIGHT
        if position == maxPos:
            direction = LEFT

    return movement


#main function
if __name__ == '__main__':
    #requests = [98, 183, 37, 122, 14, 124, 65, 67]
    requests = [2069, 1212, 2296, 2800, 544, 1618, 356, 1523, 4965, 3681]
	
    initialPosition = int(sys.argv[1])
    
    print ("\tFCFS = " + str(FCFS(requests, initialPosition)))
    
    print ("\tSSTF = " + str(SSTF(requests, initialPosition)))
    
    print ("\tSCAN = " + str(SCAN(requests, initialPosition)))
    
    print ("\tC-SCAN = " + str(C_SCAN(requests, initialPosition)))
    
    print ("\tLOOK = " + str(LOOK(requests, initialPosition)))
