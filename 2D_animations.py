import math
text_2D = '''
012345
012345
012345
012345
012345
'''
print(text_2D)

effects_2D = []


y = 0
for char in text_2D: #Effects setup
    if char == "\n":
        y+=1
        effects_2D.append([])
    else:
        effects_2D[y-1].append(0)
effects_2D.pop(-1)


effects_2D[1][2] = [1,2]
def handle_effects(text):
    output = ""
    for y in range(len(effects_2D)):

        output += "\n"

        for x in range(len(effects_2D[y])):
            if type(effects_2D[y][x]) == int:
                match effects_2D[y][x]:
                    case 1: output += " "
                    case _: output += text[y*7+x+1]

            elif type(effects_2D[y][x]) == list:
                match effects_2D[y][x][0]: #Reserve the spots
                    case 1: output += " "; effects_2D[y][x][1]-=1
                    case 2:
                        pass


                if effects_2D[y][x][1] <= 0:
                    effects_2D[y][x] = 0

    for y in range(len(effects_2D)): #Turn reservations into regulars
        for x in range(len(effects_2D[y])):
            if type(effects_2D[y][x]) == list:
                effects_2D[y][x][0] = math.floor(effects_2D[y][x][0])

    return output
    

for i in range(4):
    print(handle_effects(text_2D))
