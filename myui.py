import TXT
import date
PATH = []
THEMES = {
    "ocean": 24,
    "lavender": 60,
    "rose": 89,
    "emerald": 22,
    "gold": 94,
    "cyberpunk": 54,
    "sunset": 130,
    "ice": 24,
    "forest": 58,
    "crimson": 52,
}
COLORS = {
    "ocean": 45,
    "lavender": 183,
    "rose": 211,
    "emerald": 84,
    "gold": 220,
    "cyberpunk": 201,
    "sunset": 215,
    "ice": 159,
    "forest": 150,
    "crimson": 203,
}
BACKGROUNDS = {
    "ocean": 31,
    "lavender": 141,
    "rose": 168,
    "emerald": 35,
    "gold": 178,
    "cyberpunk": 51,
    "sunset": 203,
    "ice": 117,
    "forest": 107,
    "crimson": 160,
}
BORDERS = {
    "single":  "┌┐└┘─│├┤┬┴┼",
    "double":  "╔╗╚╝═║╠╣╦╩╬",
    "rounded": "╭╮╰╯─│├┤┬┴┼",
    "heavy":   "┏┓┗┛━┃┣┫┳┻╋",
    "block": "████▀█▌▐███",
    "dashed": "┌┐└┘╌╎├┤┬┴┼",
    "heavy_dashed": "┏┓┗┛╍╏┣┫┳┻╋",
}
ARROWS = {
    "classic": "❯",
    "double": "»",
    "bold": "➤",
    "modern": "➜",
    "triangle": "▶",
    "long": "⟶",
    "curved": "➥",
    "terminal": ">",
    "double_arrow": "⇒",
}
#UleftC/0,UrightC/1,middleV/5,middleSL/6,middleSR/7,line/4,BleftC/2,BrightC/3,lineB/8,lineU9,plus/10
border = TXT.check_info("settings.txt","border","border")
arrow = TXT.check_info("settings.txt","arrow","arrow")
theme = TXT.check_info("settings.txt","theme","theme")
color = TXT.check_info("settings.txt","color","color")
background = TXT.check_info("settings.txt","background","background")

def add_path(path):
    PATH.append(path)

def show_path():
    print(inline((ARROWS[arrow] + " ").join(PATH)))

def back_path(times=1):
    if PATH:
        for i in range(times):
            PATH.pop()

def set_theme(name):
    global theme
    TXT.edit_info("settings.txt","theme",name)
    theme = TXT.check_info("settings.txt","theme","theme")

def set_color(name):
    global color
    TXT.edit_info("settings.txt","color", name)
    color = TXT.check_info("settings.txt","color","color")

def set_background(name):
    global background
    TXT.edit_info("settings.txt","background", name)
    background = TXT.check_info("settings.txt","background","background")

def set_border(name):
    global border
    TXT.edit_info("settings.txt","border", name)
    border = TXT.check_info("settings.txt","border","border")

def set_arrow(name):
    global arrow
    TXT.edit_info("settings.txt","arrow", name)
    arrow = TXT.check_info("settings.txt","arrow","arrow")

def outline(txt):
    return f"\033[38;5;{THEMES[theme]}m{txt}\033[0m"

def inline(txt):
    return f"\033[38;5;{COLORS[color]}m{txt}\033[0m"

def customise(txt, fc, bgc):
    return f"\033[38;5;{fc}m\033[48;5;{bgc}m{txt}\033[0m"

def paint(txt, fc):
    return f"\033[38;5;{fc}m{txt}\033[0m"

def error(txt):
    print(paint(txt + " ✗", 196))

def success(txt):
    print(paint(txt + "✓✓", 82))

def warning(txt):
    print(paint(txt + "!", 196))

#def info(txt):
   # print(paint("ℹ " + txt, 45))

def button(number,txt,width=1):
    return customise(f"{str(number).center(width)}",16,BACKGROUNDS[background]) + " " + txt


def delay(speed=10000000):
    for i in range(speed):
        pass

#little bugs
def animated_arrow(txt, cycles=1, speed=14000000):
    global ARROWS
    global arrow
    arrows = [ARROWS[arrow]+"  ", " "+ARROWS[arrow]+" ","  "+ARROWS[arrow]," "+ARROWS[arrow]+" "]
    for i in range(cycles):
        for arrow in arrows:
            print("\r"+ txt  + customise(arrow + " ",16,BACKGROUNDS[background]) + " ", end="" , flush=True)
            delay(speed)
    print("\r" + customise(arrows[0], 16, THEMES[theme]) + " " + txt + " ")

def menu(width, contant, title,path=""):
    print()
    if path:
        add_path(path)
        show_path()
    print(outline(BORDERS[border][0] + BORDERS[border][4]) + " " + inline(title) + " " + outline(BORDERS[border][4] * ((width - 3) - len(title))  + BORDERS[border][1]))
    print(outline(BORDERS[border][5] + " " * width + BORDERS[border][5]))

    order = 0
    number_width = len(str(len(contant)))
    for i in contant:
        order += 1
        print(outline(BORDERS[border][5]) + " " + button(order, i.ljust(width - number_width -2), number_width) + outline(BORDERS[border][5]) + "\n" + outline(BORDERS[border][5]) + " " * width + outline(BORDERS[border][5]))
    print(outline(BORDERS[border][2] + BORDERS[border][4] * width + BORDERS[border][3]))


    while True:
        try:
            choice = int(input(inline("Select an option") + customise(ARROWS[arrow] + " ",16,BACKGROUNDS[background]) + " "))
            if 1<=choice<=len(contant):
                return (choice)
        except ValueError:
            print(outline("Please enter a vaild option"))
            continue

def taple(headers,rows,padding=2,color=None):
    widths = []
    for i in headers:
        widths.append(len(str(i)))

    for row in rows:
        for i in range(len(row)):
            widths[i] = max(widths[i], len(str(row[i])))

    for i in range(len(widths)):
        widths[i] += padding

    parts = []
    for i in widths:
        parts.append(BORDERS[border][4]*i)

    top = outline(BORDERS[border][0] + BORDERS[border][8].join(parts) + BORDERS[border][1])
    middle = outline(BORDERS[border][6] + BORDERS[border][10].join(parts) + BORDERS[border][7])
    bottom = outline(BORDERS[border][2] + BORDERS[border][9].join(parts) + BORDERS[border][3])

    print(top)
    print(outline(BORDERS[border][5]), end="")

    for i in range(len(headers)):
        print(" " + str(headers[i]).ljust(widths[i]-2) + " ", end=outline(BORDERS[border][5]))
    print()
    print(middle)

    for row in rows:
        print(outline(BORDERS[border][5]), end="")
        for i in range(len(row)):
            value = str(row[i])
            cell = value.ljust(widths[i]-2)

            if color and value in color:
                cell = paint(cell,color[value])
            print(" " + cell + " ", end=outline(BORDERS[border][5]))
        print()
    print(bottom)
    return sum(widths) + 8

def move(direction, steps=1):
    directions = {
        "u": "A",
        "d": "B",
        "r": "C",
        "l": "D"
    }
    print(f"\033[{steps}{directions[direction]}",end="", flush=True)

def clear():
    print("\033[0m\033[2J\033[3J\033[H", end="", flush=True)

def clear_line():
    print("\033[2K\r", end="", flush=True)

def clear_input(number):
    print(f"\033[{number}X", end="", flush=True)

def hidden_input():
    print("\033[8m", end="", flush=True)
    try:
        return input()
    finally:
        print("\033[28m", end="", flush=True)

def hide_cursor():
    print("\033[?25l", end="", flush=True)

def show_cursor():
    print("\033[?25h", end="", flush=True)

def input_box(width,padding,color):
    input_box_top = outline(BORDERS[border][5] + (' ' * padding) + paint(BORDERS[border][0] + BORDERS[border][4] * (width - (2 * padding + 2)) + BORDERS[border][1],color) + outline((' ' * padding) + BORDERS[border][5]))
    input_box_middle = outline(BORDERS[border][5] + (' ' * padding) + paint(BORDERS[border][5] + ' ' * (width - (2 * padding + 2)) + BORDERS[border][5],color) + outline((' ' * padding) + BORDERS[border][5]))
    input_box_bottom = outline(BORDERS[border][5] + (' ' * padding) + paint(BORDERS[border][2] + BORDERS[border][4] * (width - (2 * padding + 2)) + BORDERS[border][3],color) + outline((' ' * padding) + BORDERS[border][5]))
    return print("\n".join([input_box_top, input_box_middle, input_box_bottom]))

def login(title,target,path,email,password,width=70, padding=4,):
    print()
    add_path(path)
    show_path()
    top = outline(BORDERS[border][0] + BORDERS[border][4]) + " " + inline(title) + " " + outline(BORDERS[border][4] * ((width - 3) - len(title)) + BORDERS[border][1])
    middle = outline(BORDERS[border][5] + " " * width + BORDERS[border][5])
    bottom = outline(BORDERS[border][2] + BORDERS[border][4] * width + BORDERS[border][3])
    #DESIGN
    print(top)
    print(outline(BORDERS[border][5]) + (' '*padding) + paint('Welcome back',255) + ' ' * ((width-padding) - len("Welcome back" )) + outline(BORDERS[border][5]))
    print(outline(BORDERS[border][5]) + (' '*padding) + paint('Sign in to be able to continue work',240) + ' ' * ((width-padding) - len("Sign in to be able to continue work" )) + outline(BORDERS[border][5]))
    print(middle)
    print(outline(BORDERS[border][5]) + (' '*padding) + paint('Email', 240) + ' ' * ((width - padding) - len("Email")) + outline(BORDERS[border][5]))
    input_box(width,padding,THEMES[theme])
    print(middle)
    print(outline(BORDERS[border][5]) + (' ' * padding) + paint('Password', 240) + ' ' * ((width - padding) - len("Password")) + outline(BORDERS[border][5]))
    input_box(width,padding,THEMES[theme])
    print(middle)
    print(middle)
    print(bottom)
    #inputs
    move("u",10)
    move("r",padding + 3)
    while True:
        value_1 = input()
        move("d",4)
        move("r",padding + 3)
        value_2 = hidden_input()
        if email(target,value_1) and password(target,value_2):
            move("d", 1)
            move("r", padding + 3)
            clear_input(len("Incorrect Password or Email")+2)
            success("Access Granted")
            move("u",4)
            input_box(width,padding,2)
            move("u",8)
            input_box(width,padding,2)
            move("r",padding + 3)
            move("u",2)
            print(value_1)
            move("d",9)
            for i in range(2):
                back_path()
            return
        else:
            move("d", 1)
            move("r", padding + 3)
            error("Incorrect Password or Email")
            move("u", 4)
            input_box(width, padding, 1)
            move("u", 8)
            input_box(width, padding, 1)
            move("r", padding + 3)
            move("u", 2)
            continue

def page_range(count,page,page_size=5):
    start = (page-1) * page_size
    end = min(start + page_size, count)
    return start,end

def total_page(count,page_size):
    pages = count // page_size
    if count % page_size != 0:
        pages += 1
    return pages

def page_bar(page,pages):
    options = []
    if page > 1:
        options.append(button("P","Previous",3))
    options.append(inline(f" {page} of {pages} "))
    if page < pages:
        options.append(button("N","Next",3))
    print(" ".join(options))

def select_vehicle(rows):
    vehicle_id =  input(inline("Enter vechile ID ") + customise(ARROWS[arrow] + " ", 16, BACKGROUNDS[background]) + " ")
    for row in rows:
        if str(row[0]).strip() == vehicle_id:
            return vehicle_id
    return None

# i will edit it i the future to fit the cust=omer and bookings taples
def vechiles(headers,page_size=10):
    vechiles_mark = {
        "available": 82,
        "rented": 196,
        "maintenance": 220
    }
    page = 1
    count = len(TXT.all_file_values("VEHICLES.txt", "tst", ["id"]))
    pages = total_page(count,page_size)
    if count == 0:
        warning("No vehicles found")
        input(inline("Press enter to continue"))
        return
    add_path("VECHICLES")
    while True:
        start,end = page_range(count,page,page_size)
        rows = TXT.vehicles_table("VEHICLES.txt", [start+1,end], "tst", headers)
        print()
        show_path()
        taple(headers, rows,color=vechiles_mark)
        print()
        page_bar(page,pages)
        print()
        print(button("B","Back",3), end=" ")
        print(button("R","Reset",3), end=" ")
        print(button("S","Select",3),"\n")
        choice = input(inline("Select an option ") + customise(ARROWS[arrow] + " ", 16, BACKGROUNDS[background]) + " ").strip().upper()
        if choice == "N" and page >= pages:
            move("u",4)
            move("r",23)
            warning("NO more pages found")
            page-=1
            move("r",20)
            move("d",2)
            clear_input(1)
        if choice == "N":
            page+=1
            clear()
        elif choice == "P" and page>1:
            page-=1
            clear()
        elif choice == "B":
            back_path(2)
            return False,None
        elif choice == "R":
            page=1
            clear()
        elif choice == "S":
            selected = select_vehicle(rows)
            if selected is not None:
                if "available" in TXT.values("VEHICLES.txt", str(selected), "tst", "status"):
                    clear()
                    return True,selected
                else:
                    error("This vehicle is not available")
                    input(inline("Press enter to continue"))
            else:
                error("Invalid vehicle ID")
                input(inline("Press enter to continue"))
            clear()
        else:
            clear()

def info_line(txt,width,padding,color):
    txt = str(txt)
    print(outline(BORDERS[border][5])+" "*padding+paint(txt,color)+" "*(width-(padding*2)-len(txt))+" "*padding+outline(BORDERS[border][5]))

def double_info_line(key1,value1,key2,value2,width,padding=2):
    key1 = str(key1)
    value1 = str(value1)
    key2 = str(key2)
    value2 = str(value2)
    gap = 4
    available_width = width-(padding*2)-gap
    left_width = available_width//2
    right_width = available_width-left_width
    space1 = left_width-len(key1)-len(value1)
    space2 = right_width-len(key2)-len(value2)
    print(outline(BORDERS[border][5])+" "*padding+paint(key1,240)+" "*space1+paint(value1,255)+" "*gap+paint(key2,240)+" "*space2+paint(value2,255)+" "*padding+outline(BORDERS[border][5]))

def vechiles_rental(selected,title="RENTAL",padding=2,):
    show_path()
    keys = ["id","model","year","gear","category","seats","fuel","color","rm/day","status","deposit"]
    labels = ["Vehicle ID","Model","Year","Gear","Category","Seats","Fuel","Color","Daily Rate","Status","Deposit"]
    vechile = {}
    max_width = 0
    for i in range(len(keys)):
        key = keys[i]
        value = TXT.values("VEHICLES.txt",str(selected),"tst",key)
        vechile[key] = str(value[0]).strip() if value else ""
        max_width = max(max_width,len(labels[i])+len(vechile[key]))
    gap = 4
    space = 30
    half_width = max_width + space
    width = (half_width*2)+(padding*2)+gap
    width = max(width,len("VEHICLES INFORMATION")+padding*2,len(title)+3)
    top = outline(BORDERS[border][0]+BORDERS[border][4])+" "+inline(title)+" "+outline(BORDERS[border][4]*(width-3-len(title))+BORDERS[border][1])
    middle = outline(BORDERS[border][5]+" "*width+BORDERS[border][5])
    bottom = outline(BORDERS[border][2]+BORDERS[border][4]*width+BORDERS[border][3])
    sector = outline(BORDERS[border][6] + BORDERS[border][4] * width + BORDERS[border][7])
    return_date = "----\\--\\--"
    cost = "--"
    total_cost = "--RM"
    refund_deposit = f"{float(vechile["deposit"]):.2f}RM"
    # DESIGN
    print(top)
    print(middle)
    info_line("VEHICLES INFORMATION",width,padding,COLORS[color])
    print(middle)
    double_info_line("Vehicle ID",vechile["id"],"Model",vechile["model"],width,padding)
    double_info_line("Year",vechile["year"],"Gear",vechile["gear"],width,padding)
    double_info_line("Category",vechile["category"],"Seats",vechile["seats"],width,padding)
    double_info_line("Fuel",vechile["fuel"],"Color",vechile["color"],width,padding)
    double_info_line("Daily Rate",vechile["rm/day"]+"RM","Status",vechile["status"],width,padding)
    double_info_line("Deposit",vechile["deposit"],"","",width,padding)
    print(middle)
    print(sector)
    info_line("RENTAL PERIOD",width,padding,COLORS[color])
    info_line("Star date (YYYY\\MM\\DD)",width,padding,240)
    input_box(width,padding,THEMES[theme])
    print(middle)
    info_line("Rental duration(Days)", width, padding, 240)
    input_box(width,padding,THEMES[theme])
    print(middle)
    print(outline(BORDERS[border][5])+" "*padding+paint("Return date",240)+" "*(width-len("Return date")-len(return_date)-padding*2)+paint(return_date,255)+" "*padding+outline(BORDERS[border][5]))
    print(sector)
    info_line("RENTAL SUMMARY",width,padding,COLORS[color])
    print(outline(BORDERS[border][5]) + " " * padding + paint("Rental cost: ", 240)+paint(cost,255)+" "*( width - len("Rental cost: ") - len(cost) - padding * 2)+ " " * padding + outline(BORDERS[border][5]))
    print(outline(BORDERS[border][5]) + " " * padding + paint("Refundable deposit: ", 240)+paint(refund_deposit,255)+" "*( width - len("Refundable deposit: ") - len(refund_deposit) - padding * 2)+ " " * padding + outline(BORDERS[border][5]))
    print(sector)
    print(outline(BORDERS[border][5]) + " " * padding + paint("Total payment", 240) + " " * ( width - len("Total payment") - len(total_cost) - padding * 2) + paint(total_cost, 255) + " " * padding + outline(BORDERS[border][5]))
    print(sector)
    options = button("B", "Back", 3) + "   " + button("E", "Edit", 3) + "   " + button("C", "Continue", 3)
    options_width = len(" B  Back    E  Edit    C  Continue")
    left_space = (width - options_width) // 2
    right_space = width - options_width - left_space
    print(outline(BORDERS[border][5]) + " " * left_space + options + " " * right_space + outline(BORDERS[border][5]))
    print(bottom)
   #inputs
    move("u",18)
    move("r",padding+3)
    start_date = input()
    statue , output = date.vaild_date(start_date)
    if statue:
        move("u",2)
        input_box(width,padding,2)
        move("r",padding+3)
        move("u",2)
        print(start_date)
        input()
    else:
        move("r",padding+3)
        move("d",1)
        print(error(output))










    back_path(3)

def change_theme():
    border_options = [option.upper() for option in BORDERS if option != border] + ["SKIP"]
    theme_options = [option.upper() for option in THEMES if option != theme] + ["SKIP"]
    arrow_options = [option.upper() for option in ARROWS if option != arrow] + ["SKIP"]

    change_theme = menu(40, theme_options, "THEMES","THEMES")
    selected_theme = theme_options[change_theme - 1]
    if selected_theme != "SKIP":
        set_theme(selected_theme.lower())
        set_color(selected_theme.lower())
        set_background(selected_theme.lower())
    clear()
    change_border = menu(40, border_options, "STYLE","STYLE")
    selected_border = border_options[change_border - 1]
    if selected_border != "SKIP":
        set_border(selected_border.lower())
    clear()
    change_arrow = menu(40, arrow_options, "ARROWS","ARROWS")
    selected_arrow = arrow_options[change_arrow - 1]
    if selected_arrow != "SKIP":
        set_arrow(selected_arrow.lower())
    clear()
    back_path(4)

def main():
    while True:
        clear()
        x = menu(30,["ADMIN","READ","EXIT","CHANGE THEME"],"CONTROL")
        clear()
        if x == 1:
            PATH.append("CONTROL")
            login("ADMIN","admin","ADMIN",email_login,password_login)
            input(inline(" Press enter to continue "))
        elif x == 2:
            PATH.append("CONTROL")
            status, selected_vehicle = vechiles(["ID", "MODEL", "YEAR", "GEAR", "SEATS","STATUS","RM/DAY"])
            if status:
                PATH.append("RENTAL")
                vechiles_rental(selected_vehicle)
        elif x == 3:
            return
        elif x == 4:
            PATH.append("CONTROL")
            change_theme()


if __name__ == "__main__":
    #main()
    vechiles_rental(63)

