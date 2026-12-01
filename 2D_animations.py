import math
import random
import time

text_2D = '''
01234567
01
01234567
01234567
01234567
'''

test_text = '''
        
        

  MOR   
        
        
        
'''

print(text_2D)

effects_2D = []
width = 8+1


def clean_text(text):
    output = ""
    line_width = 0
    for char in text:
        line_width += 1
        print(char, " wd", line_width)
        if char == "\n":

            if line_width != width:
                output += " "* (width - line_width)
            line_width = 0
            print(output)
            print()
        output += char

    output = output.removeprefix(" "*(width-1))

    return output
                


def handle_effects(text):
    output = ""
    for y in range(len(effects_2D)):

        output += "\n"

        for x in range(len(effects_2D[y])):
            if type(effects_2D[y][x]) == int:
                match effects_2D[y][x]:
                    case 1: output += " "
                    case _: output += text[y*width+x+1]

            elif type(effects_2D[y][x]) == list:
                match effects_2D[y][x][0]: #Reserve the spots
                    case 1: output += " "; effects_2D[y][x][1]-=1
                    case 2:
                        if y-1 >= 0 and effects_2D[y-1][x] == 0: effects_2D[y-1][x] = [2.1, random.randint(0,effects_2D[y][x][1])]
                        if y+1 < len(effects_2D) and effects_2D[y+1][x] == 0: effects_2D[y+1][x] = [2.1, random.randint(0,effects_2D[y][x][1])]

                        if x-1 >= 0 and effects_2D[y][x-1] == 0: effects_2D[y][x-1] = [2.1, random.randint(0,effects_2D[y][x][1])]
                        if x+1 < len(effects_2D[y]) and effects_2D[y][x+1] == 0: effects_2D[y][x+1] = [2.1, random.randint(0,effects_2D[y][x][1])]

                        output += "X"

                        effects_2D[y][x][1] -= 1
                    case _:
                        output += "x" #text[y*width+x+1]
                        


                if effects_2D[y][x][1] <= 0:
                    effects_2D[y][x] = 4

    for y in range(len(effects_2D)): #Turn reservations into regulars
        for x in range(len(effects_2D[y])):
            if type(effects_2D[y][x]) == list:
                effects_2D[y][x][0] = math.floor(effects_2D[y][x][0])

    return output

def clear_effects(text):
    global effects_2D
    effects_2D = []
    y = 0
    for char in text: #Effects setup
        if char == "\n":
            y+=1
            effects_2D.append([])
        else:
            effects_2D[y-1].append(0)
    effects_2D.pop(-1)



def run(text):
    clear_effects(text)


    for i in range(20):
        effects_2D[2][3] = [2,3]
        for i in range(10):
            print(handle_effects(text))
            time.sleep(0.1)

        clear_effects(text)
        print(handle_effects(text))
        time.sleep(1)


run(clean_text(test_text))