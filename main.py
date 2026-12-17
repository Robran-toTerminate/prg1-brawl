import random
import time
import math


DISPLAY_WIDTH = 100
DISPLAY_HEIGHT = 10

color_grid = [
    [], #Denna är bara en buffer, används ej
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0],
    [0,0,0,0,0,0,0,0,0,0,0,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,2,2,2,2,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,2,0,0,0,0,0,0,2,2,2,2,0],
    [2,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0],
    [2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0],
    [2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,2,2,0],
    [0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,3,3,0],
    [3,3,3,3,3,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,3,3,0],
    [3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,2,2,2,0],
    [],
    [],
    [0]]
class COLORS(): 
    NONE = '\033[0m'
    NONE_I = 0

    RED = '\033[91m'
    RED_I = 1

    BLUE = '\033[34m'
    BLUE_I = 2

    GREEN = '\033[32m'
    GREEN_I = 3


colormode = False


class GAME_STAGES():
    PLAYER_TURN = 0
    ENEMIE_TURN = 1
    UPKEEP = 2

    PLAYER_WIN = 3
    PLAYER_LOSS = 4
game_stage = GAME_STAGES.PLAYER_TURN

class STADS_TYPER():
    TOM = 0
    FABRIK = 1
    MORTAR = 2

    RUIN = -1
class Stad():
    def __init__(self, visas:bool):
        self.stads_typ = STADS_TYPER.TOM
        self.hp = 10
        self.visas = visas

class SIDE_PANEL_STATE():
    IDLE = 0
    SELECTION = 1
    BUILD = 2

    NOTIFICATION = 3
    STATS = 4
side_panel_state = SIDE_PANEL_STATE.STATS
side_panel_message = ""

antal_fiendestäder = 3
städer = [Stad(False),Stad(False), Stad(False), Stad(True), Stad(True), Stad(True)]
stads_namn = ["FIENDESTAD","FIENDESTAD","FIENDESTAD", "Helsingfors", "Umeå", "Lycksele"]

spelare_pengar = 100
fiende_pengar = 100

spelare_attackstyrka = 1
spelare_attackstyrka_mult = 1
fiende_attackstyrka = 1


selected_city = 0
selected_action = 0

sp_friendly_actions = ["BUILD", "PROPAGANDA","RENAME", "RETURN"]
sp_enemie_actions   = ["ATTACK", "SPY", "RETURN"]

build_options = ["BUILD BUNKERS", "BUILD CANNON", "RETURN"]


enemie_last_action = ""

enemie_ai_version = 2

def get_city_ascii(stad, stad_i = antal_fiendestäder): #Byt ut mot asciin
    if stad.visas != True:
        if stad.stads_typ == STADS_TYPER.RUIN:
            return "..."
        
        return "???"

    match stad.stads_typ:
        case STADS_TYPER.TOM:
            if stad_i < antal_fiendestäder:
                return "---"
            return "TOM"
        case STADS_TYPER.FABRIK:
            return "FAB"
        case STADS_TYPER.MORTAR:
            return "7-o"
        case STADS_TYPER.RUIN:
            return "..."
def s(stad): #Dåligt namn men de ä ba för att show_scene ska va läsbart
    ascii = get_city_ascii(städer[stad], stad)
    if stad == selected_city:
        return f"[{ascii}] "
    else:
        return f" {ascii}  "

def panel_option(line):
    sc_status_friend = selected_city>antal_fiendestäder-1

    try:
        if side_panel_state == SIDE_PANEL_STATE.SELECTION:
            if sc_status_friend:
                return sp_friendly_actions[line]
            else:
                return sp_enemie_actions[line]
        else:
            return build_options[line]
    except IndexError:
        return ""
def p_o(line): #Se s() metoden. Står för panel option
    global selected_action
    option = panel_option(line)

    if line == selected_action:
        return f"{option} <---"
    else:
        return f"{option}"

def s_hp(): #Se s() metoden. Står för stad hp

    if städer[selected_city].visas == False:
        return "HIDDEN"
    
    return round(städer[selected_city].hp, 0)

def side_panel(line):
    global side_panel_state

    if side_panel_state == SIDE_PANEL_STATE.NOTIFICATION:
        match line:
            case 0: return f"|               "
            case 1: return f"|   {side_panel_message}   "
            case 2: return f"|               "
            case 3: return f"|               "
            case 4: return f"|   Press d for stats  "
            case 5: return f"|               "
            case _: return f"|               "
    elif side_panel_state == SIDE_PANEL_STATE.STATS:
        match line:
            case 0: return f"|   - DESTROY their cities - "
            case 2: return f"| Attack Power: {round(spelare_attackstyrka*spelare_attackstyrka_mult,2)}     "
            case 3: return f"|               "
            case 4: return f"|               "
            case 5: return f"| Enter d to return here  "
            case 6: return f"| Try writing 'w' or 's'!"
            case 7: return f"|          "
            case _: return f"|               "

    elif side_panel_state != SIDE_PANEL_STATE.IDLE:
        match line:
            case 0: return f"|  {stads_namn[selected_city]}     "
            case 1: return f"|               "
            case 2: return f"|{p_o(0)}        "
            case 3: return f"|{p_o(1)}        "
            case 4: return f"|{p_o(2)}        "
            case 5: return f"|{p_o(3)}        "
            case 6: return f"|  HP: {s_hp()} "
            case 6: return f"|  HP: {s_hp()} "
            case _: return f"|               "

    else:
        match line:
            case 0: return f"|                "
            case 1: return f"|   {enemie_last_action}             "
            case 2: return f"|                "
            case 3: return f"|   Your turn!     "
            case 4: return f"|                "
            case 5: return f"|                "
            case _: return f"|                "
def show_scene():
    #Anledningen till att det görs på det här viset är att städerna aldrig rör sig, 
    #och det här ger mig möjlighet att designa ett spelets utseende enkelt, 
    #+ att städerna inte är placerade på en grid, det är lite huller om buller
    print("\033c",end="")

    print(colorize(f'''
            #"###           /               {side_panel(0)}
     {s(0)}   #"         ███    {s(3)} █    {side_panel(1)}
               {s(2)}   ███ █      ██ █     {side_panel(2)}
    █                  ██    █              {side_panel(3)}
    █  {s(1)}        ██                     {side_panel(4)}
   █                █  █     {s(4)}         {side_panel(5)}
             ██  ███               # #      {side_panel(6)}
  # #           ██   {s(5)}       ###"      {side_panel(7)}
 #"###         █                            {side_panel(8)}
'''))

def notify(message,t = 1):
    global side_panel_state, side_panel_message
    print("\033c",end="")
    last_state = side_panel_state
    side_panel_state = SIDE_PANEL_STATE.NOTIFICATION
    side_panel_message = message
    show_scene()
    time.sleep(t)
    side_panel_state = last_state
    show_scene()
def show_effect(message, city_i, effect):
    global side_panel_state, side_panel_message
    last_state = side_panel_state
    side_panel_state = SIDE_PANEL_STATE.NOTIFICATION
    side_panel_message = message
    text = (f'''
            #"###           /               {side_panel(0)}
     {s(0)}   #"         ███    {s(3)} █    {side_panel(1)}
               {s(2)}   ███ █      ██ █     {side_panel(2)}
    █                  ██    █              {side_panel(3)}
    █  {s(1)}        ██                     {side_panel(4)}
   █                █  █     {s(4)}         {side_panel(5)}
             ██  ███               # #      {side_panel(6)}
  # #           ██   {s(5)}       ###"      {side_panel(7)}
 #"###         █                            {side_panel(8)}
''')
    text = clean_text(text)


    clear_effects(text)

    match city_i:
        case 0: effects_2D[1][6] = effect
        case 1: effects_2D[4][9] = effect
        case 2: effects_2D[2][17] = effect
        case 3: effects_2D[1][33] = effect
        case 4: effects_2D[5][31] = effect
        case 5: effects_2D[7][23] = effect
        case _: effects_2D[3][14] = effect

    print("\033c",end="")
    for z in range(3):
        handled = handle_effects(text)
        print(colorize(handled))
        time.sleep(0.1)
        print("\033c",end="")

    clear_effects(text)
    print(colorize(handle_effects(text)))
    time.sleep(1)
    side_panel_state = last_state




#Effects
effects_2D = []
width = 100+1

def clean_text(text):
    output = ""
    line_width = 0
    for char in text:
        line_width += 1
        #print(char, " wd", line_width)
        if char == "\n":

            if line_width != width:
                output += " "* (width - line_width)
            line_width = 0
            print(output)
            print()
        output += char

    output = output.removeprefix(" "*(width-1))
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
def handle_effects(text):
    output = ""
    for y in range(len(effects_2D)):
        output += "\n"


        for x in range(len(effects_2D[y])):            
            if type(effects_2D[y][x]) == int:
                match effects_2D[y][x]:
                    case 1: output += " "
                    case _: 
                        if text[y*width+x+1] != "\n":
                            output += text[y*width+x+1]
                        else:
                            output += ""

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

def colorize(text):
    if not colormode:
        return text


    output = ""
    output += COLORS.NONE
    last_color = 0


    y = 0
    x = 0
    for char in text:
        if y < len(color_grid) and x < len(color_grid[y]) and color_grid[y][x] != last_color:
            match color_grid[y][x]:
                case COLORS.NONE_I:
                    last_color = COLORS.NONE_I
                    output+= COLORS.NONE

                case COLORS.RED_I:
                    last_color = COLORS.RED_I
                    output+= COLORS.RED

                case COLORS.BLUE_I:
                    last_color = COLORS.BLUE_I
                    output+= COLORS.BLUE

                case COLORS.GREEN_I:
                    last_color = COLORS.GREEN_I
                    output+= COLORS.GREEN
        if char == "X" or char == "x":
            last_color = COLORS.RED_I
            output+= COLORS.RED

        output += char
        x += 1
        if char == "\n":
            x = 0
            y+= 1
        
        


    
    return output

#--

effects_grid = []

def handle_effect(game_scene):
    if effects_grid == []:
        pass



def handle_input():
    global selected_city, selected_action, side_panel_state
    command = input("").lower()

    if side_panel_state == SIDE_PANEL_STATE.STATS:
        side_panel_state = SIDE_PANEL_STATE.IDLE

    match command:
        
        case "w":
            if side_panel_state == SIDE_PANEL_STATE.IDLE:
                selected_city -=1
            else:
                selected_action -=1
        case "s":
            if side_panel_state == SIDE_PANEL_STATE.IDLE:
                selected_city +=1
            else:
                selected_action +=1
        case "d":
            if side_panel_state == SIDE_PANEL_STATE.IDLE:
                side_panel_state = SIDE_PANEL_STATE.STATS

        case "":
            if side_panel_state == SIDE_PANEL_STATE.IDLE:
                side_panel_state = SIDE_PANEL_STATE.SELECTION
            elif side_panel_state == SIDE_PANEL_STATE.STATS:
                pass
            else:
                if panel_option(selected_action) == "RETURN":
                    side_panel_state = SIDE_PANEL_STATE.IDLE
                    selected_action = 0
                else:
                    if panel_option(selected_action) == "BUILD":
                        side_panel_state = SIDE_PANEL_STATE.BUILD
                    else:
                        handle_command(selected_city,panel_option(selected_action))
                        side_panel_state = SIDE_PANEL_STATE.IDLE
                        selected_action = 0
        case "d":
            enemie_logic_MK1()
    

    if selected_city > len(städer)-1:
        selected_city = 0
    elif selected_city < 0:
        selected_city = len(städer)-1

    if selected_action > 3: #4 actions minus 1
        selected_action = 0
    elif selected_action < 0:
        selected_action = 2            
def handle_command(target_city:int, command:str, enemie_move = False):
    global spelare_attackstyrka, fiende_attackstyrka, spelare_pengar, spelare_attackstyrka_mult
    print(stads_namn[target_city], command)

    if städer[target_city].hp <= 0:
        if not enemie_move:
            notify("Det här är en ruin, du kan inte göra något här", 1.5)
        return

    #Build commands
    match command:
        case "BUILD BUNKERS":
            städer[target_city].hp += random.randint(2,4)
            if enemie_move == False:
                notify("Dina bunkrar ökade stadens hp, nu: "+ str(städer[target_city].hp)+ "hp",2)
            else:
                notify(enemie_last_action)
        case "BUILD CANNON":
            if städer[target_city].stads_typ == STADS_TYPER.TOM:
                städer[target_city].stads_typ = STADS_TYPER.MORTAR
                if not enemie_move:
                    notify("Din attackstyrka har ökats")
            else:
                if not enemie_move:
                    notify("Du har redan byggt här")
                    return


        case "PROPAGANDA":
            spelare_attackstyrka_mult += 0.2
            spelare_pengar *= 1.2
            notify("Attackstyrka ökades med 20%", 2)
        case "RENAME":
            new_name = input("New name: ")
            if len(new_name) <= 30:
                stads_namn[target_city] = new_name
                notify(new_name + " has been renamed!", 2)
            else:
                notify("Name too long, max 30 characters")
            return


        case "ATTACK":
            städer[target_city].hp -= spelare_attackstyrka*spelare_attackstyrka_mult
            if städer[target_city].hp < 0.1:
                städer[target_city].stads_typ = STADS_TYPER.RUIN
                städer[target_city].hp = 0
            show_effect("You attacked!", target_city, [2,1])
        case "ENEMIE_ATTACK":
            städer[target_city].hp -= fiende_attackstyrka
            if städer[target_city].hp < 0.1:
                städer[target_city].stads_typ = STADS_TYPER.RUIN
                städer[target_city].hp = 0
            show_effect(enemie_last_action, target_city,[2,1])


        case "SPY":
            städer[target_city].visas = True

        case "":
            match random.randint(0,1): #Lite flavour text om man lyckas hitta secret 4de option
                case 0:
                    notify("Stadens invånare hatar dig", 3)
                case 1:
                    notify("Staden är vacker, synd att den är fiendens", 3)
            return

    next_game_stage()
        


def enemie_logic_MK1():
    global enemie_last_action
    target_city = random.randint(0,len(städer)-1)
    enemie_last_action = "Enemie worked in secrecy"

    if target_city < antal_fiendestäder: #Staden är en fiendestad
        if städer[target_city].stads_typ != STADS_TYPER.TOM:
            target_city = random.randint(antal_fiendestäder, len(städer)-1)
        else:
            handle_command(target_city, random.choice(["BUILD BUNKERS","BUILD CANNON"]), True)

    else: #Spelarstad
        enemie_last_action = f"{stads_namn[target_city]} was ATTACKED"
        handle_command(target_city, "ENEMIE_ATTACK", True)

        

    print(target_city)
    print(städer[target_city].stads_typ)
def enemie_logic_MK2():
    global enemie_last_action
    possible_build_city = NotImplemented
    for city_i in range(antal_fiendestäder):
        if städer[city_i].hp < 5 and städer[city_i].hp > 0 or random.randint(0,7) == 0:
            enemie_last_action = "Enemie reinforced their city"
            handle_command(city_i, "BUILD BUNKERS", True)
            return
        if städer[city_i].stads_typ != STADS_TYPER.MORTAR:
            possible_build_city = city_i

    if possible_build_city != NotImplemented:
        if random.randint(0,1) == 1:
            enemie_last_action = "Enemie worked secretly"
            handle_command(possible_build_city, "BUILD CANNON", True)
            return

    l = 0
    while True:
        l+= 1
        target_city = random.randint(0,len(städer)-1)
        if target_city >= antal_fiendestäder and städer[target_city].stads_typ != STADS_TYPER.RUIN:
            enemie_last_action = f"{stads_namn[target_city]} was ATTACKED"
            handle_command(target_city, "ENEMIE_ATTACK")
            return

        if l > 10:
            break
def enemie_logic_MK3():
    global enemie_last_action, mk3_targeted_city
    for city_i in range(antal_fiendestäder):
        if städer[city_i].hp < 10 and städer[city_i].hp > 0 and spelare_attackstyrka*spelare_attackstyrka_mult <= 3:
            enemie_last_action = "Enemie reinforced their city"
            handle_command(city_i, "BUILD BUNKERS", True)
            return

    possible_build_city = NotImplemented
    for city_i in range(antal_fiendestäder):
        if städer[city_i].stads_typ == STADS_TYPER.TOM and städer[city_i].hp >= 10:
            possible_build_city = city_i

    if possible_build_city != NotImplemented:
        handle_command(possible_build_city,"BUILD CANNON", True)
        enemie_last_action = "Enemie is working, secretly"
        return
    
    if mk3_targeted_city == NotImplemented or städer[mk3_targeted_city].stads_typ == STADS_TYPER.RUIN:
        for p_city_i in range(antal_fiendestäder, len(städer)):
            if städer[p_city_i].stads_typ != STADS_TYPER.RUIN:
                mk3_targeted_city = p_city_i
                break
        
    enemie_last_action = f"ENEMIE ATTACKED {stads_namn[mk3_targeted_city].upper()}!"
    handle_command(mk3_targeted_city, "ENEMIE_ATTACK", True)
    



mk3_targeted_city = NotImplemented





    




def next_game_stage():
    global game_stage, spelare_pengar, spelare_attackstyrka, fiende_attackstyrka

    if game_stage == GAME_STAGES.PLAYER_TURN:
        game_stage = GAME_STAGES.ENEMIE_TURN
        for stad_i in range(0, antal_fiendestäder):
            if städer[stad_i].stads_typ != STADS_TYPER.RUIN:
                break

            if stad_i == antal_fiendestäder-1: #Alla fiendestäder är ruiner, spelare vinner
                game_stage = GAME_STAGES.PLAYER_WIN
                return


    elif game_stage == GAME_STAGES.ENEMIE_TURN:
        for stad_i in range(antal_fiendestäder, len(städer)):
            if städer[stad_i].stads_typ != STADS_TYPER.RUIN:
                break

            if stad_i == len(städer)-1: #Alla städer är ruiner, spelare förlorar
                game_stage = GAME_STAGES.PLAYER_LOSS
                return
        

        game_stage = GAME_STAGES.UPKEEP

    elif game_stage == GAME_STAGES.UPKEEP:
        #notify("Your stats have been updated",2)
        fiende_attackstyrka = 1
        spelare_attackstyrka = 1
        for stad_i in range(antal_fiendestäder):
            if städer[stad_i].stads_typ == STADS_TYPER.MORTAR:
                fiende_attackstyrka += 1



        for stad_i in range(antal_fiendestäder, len(städer)):
            if städer[stad_i].stads_typ == STADS_TYPER.MORTAR:
                spelare_attackstyrka += 1

        #Fiende upkeep

        game_stage = GAME_STAGES.PLAYER_TURN


print("\033c",end="")

print(colorize(f'''
                                            |
                C O U N T R Y               |
                - B R A W L -               |
                                            |
                                            |
                                            |
            DESTROY THEIR CITIES            |
           MORTARS INCREASE DAMAGE          |
                                            |
'''))

z = input()

while True:
    print("\033c",end="")
    print(colorize(f'''
                                            |
                C O U N T R Y               |
                - B R A W L -               |
                                            |
                                            |
                                            |
             Write 1 for HD mode            |
              Otherwise write 2             |
                                            |
    '''))

    z = input()
    if z == "1":
        colormode = True
        break
    elif z == "2":
        break

while True:
    print("\033c",end="")
    print((f'''
                                            |
              - C H O O S E  -              |
                E N E M I E                 |
                                            |
                                            |
                1 : Easy                    |
                2 : Medium                  |
                3 : Hard                    |
                                            |
    '''))

    z = input()
    if z == "1":
        enemie_ai_version = 1
        break
    elif z == "2":
        enemie_ai_version = 2
        break
    elif z == "3":
        enemie_ai_version = 3
        break



while True:
    print("\033c",end="")

    if game_stage == GAME_STAGES.PLAYER_TURN:
        show_scene()
        handle_input()
    elif game_stage == GAME_STAGES.ENEMIE_TURN:
        match enemie_ai_version:
            case 1: enemie_logic_MK1()
            case 2: enemie_logic_MK2()
            case 3: enemie_logic_MK3()

        next_game_stage()



    elif game_stage == GAME_STAGES.UPKEEP:
        notify("Your stats have been updated",2)
        next_game_stage()

    if game_stage == GAME_STAGES.PLAYER_LOSS:
        show_scene()
        time.sleep(3)
        print("\033c",end="")

        print((f'''
                                            |
               Y O U    L O S T             |
                                            |
             You have no more cities        |
                                            |
                                            |
                                            |
                                            |
                                            |
    '''))
        break
    elif game_stage == GAME_STAGES.PLAYER_WIN:
        show_scene()
        time.sleep(3)
        print("\033c",end="")

        print((f'''
                                            |
                Y O U    W O N              |
                                            |
            They have no more cities        |
                                            |
                                            |
                CONGRATULATIONS             |
                                            |
                                            |
    '''))
        break

time.sleep(5)

print("\033c",end="")

print("hej") #Denna line är skriven av Valdemar
#Theo är credit till valdemars credit
print((f'''
                                            |
                C R E D I T S               |
                                            |
               Creator : Robin              |
            Valdemar: var också här         |
            Alexsander: was here            |
                                            |
             Thanks for playing!            |
                                            |
    '''))

time.sleep(10)

sigma = 100 #av Alexander
while True: 
    sigma= sigma * 999
    print(sigma)