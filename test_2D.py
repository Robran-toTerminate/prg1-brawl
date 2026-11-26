import time
import random

text_2D = '''
012345
012345
012345
012345
012345
'''

width = 6

effects_2D = []
for i in range(width):
    collumn = []
    for z in range(width):
        collumn.append(0)
    effects_2D.append(collumn)

#effects_2D[0][0] = [1,2]
effects_2D[2][2] = [2,4]

print(effects_2D)



def handle_effect_2D(text):
    global effects_2D
    output = ""

    #Initial effect update run
    for x in range(len(effects_2D)):
        for y in range(len(effects_2D[x])):
            if type(effects_2D[x][y-1]) == list:
                match effects_2D[x][y-1][0]:
                    case 2:
                        if x-1 >= 0 and x-1 < 5 and effects_2D[x-1][y-1] == 0: effects_2D[x-1][y-1] = [2.1, effects_2D[x][y-1][1]-1]
                        if x+1 >= 0 and x+1 < 5 and effects_2D[x+1][y-1] == 0: effects_2D[x+1][y-1] = [2.1, effects_2D[x][y-1][1]-1]
                        
                        if y-1 > 0 and y-1 < 4 and effects_2D[x][y-2] == 0: effects_2D[x][y-2] = [2.1, effects_2D[x][y-1][1]-1]
                        if y > 0 and y < 4 and effects_2D[x][y] == 0: effects_2D[x][y] = [2.1, effects_2D[x][y-1][1]-1]
                        effects_2D[x][y-1][1] -= 2
                    


    for collumn in range(len(text)-1):
        x = collumn//6
        y = collumn - x*6
        if y != width:

            if type(effects_2D[x][y-1]) == list:
                match effects_2D[x][y-1][0]:
                    case 1: output += "x"; effects_2D[x][y-1][1] -= 1
                    case 2:
                        output += " "
                    case 2.1:
                        effects_2D[x][y-1][0] = 2 #Finns här så att den inte ska uppdateras i effect runnen
                        output += " "

                if effects_2D[x][y-1][1] <= 0:
                    if random.randint(0,2) == 0: #Chans att återgå till ej burned out char
                        effects_2D[x][y-1] = 0
                    elif effects_2D[x][y-1][0] == 2.1:
                        effects_2D[x][y-1][1] -= random.randint(0,2)
                        if effects_2D[x][y-1][1] <= 0:
                            effects_2D[x][y-1] = 0

                    else:
                        effects_2D[x][y-1] = [2.1,0]

            else:
                output += text[collumn]
        else:
            output += text[collumn]
            continue

            


    return output

for i in range(20):
    print(handle_effect_2D(text_2D))
    print()
    time.sleep(0.1)