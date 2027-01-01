
BOLD = "\033[1m"
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
WHITE = "\033[37m"
RESET = "\033[0m"

def generate_id(filepath, prefix):
    try:
        with open(filepath, "r") as f:
            content = f.read().upper()
            if content.strip():
                if  prefix  in content.strip():
                    content = content.rsplit(prefix,1)[1]
                    if isinstance(content, str) and content.isdigit():
                        content = int(content)
                    else:
                        return 0
                else:
                    return 0
                ticket = content + 1
                return ticket
            else:
                return 0

    except FileNotFoundError:
        return 0

def saving_generated_id(filepath, prefix):
    number = f"{prefix}{str(generate_id(filepath, prefix)).zfill(3)}"
    with open(filepath, "a",) as file:
        file.write(number)
    return number

def add_vehicle(filepath, values,tag):
    with open(filepath, "a", encoding="utf-8" ) as file:
        keys = ["id", "model", "year", "plate"]
        file.write(f"\n--- {tag} ---\n")
        for key, value in zip(keys,values):
            file.write(f"{key}: {value}\n")

def print_dict(filepath,target_id, tag):
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read()

            # split the dict form each other
            sectors = content.split(f"--- {tag} ---")
            target = f"id: {target_id}"
            # searching for the wanted sector
            for sector in sectors:
                lines = [line.strip() for line in sector.strip().splitlines() if line.strip()]
                if target in lines:
                    print(f"--- {tag} ---")
                    for line in lines:
                        print(line)
                    return False
            print(f"{BOLD}{RED}ID:{RESET}{BOLD}{CYAN}{target_id}{RESET} {BOLD}{RED}was not foud!{RESET}")
            return True

def file(filepath):
    with open(filepath, "r") as f:
        content = f.read()
        return content

#return values form one record
def values(filepath, target_id, tag, keys):
    with open(filepath, "r", encoding="utf-8") as file:
        values = []
        content = file.read()
        # split the dict form each other
        sectors = content.split(f"--- {tag} ---")
        target = f"id: {target_id}"
        # searching for the wanted sector
        for sector in sectors:
            lines = [line.strip() for line in sector.strip().splitlines() if line.strip()]
            if target in lines:
                for line in lines:
                    if line.startswith(str(keys).lower()):
                        value = line.split(":")[1].strip()
                        values.append(value)

        return values

def all_file_values(filepath, tag, keys):
    with open(filepath, "r", encoding="utf-8") as file:
        row = []
        VALUES = []
        content = file.read()
        # split the dict form each other
        sectors = content.split(f"--- {tag} ---")
        # searching for the wanted sector
        for sector in sectors[1:]:
            lines = [line.strip() for line in sector.strip().splitlines() if line.strip()]
            for line in lines:
                for field in keys:
                    if str(field).lower() in line:
                        value = line.split(":")[1].strip()
                        row.append(value)
            VALUES.append(row.copy())
            row.clear()

    return VALUES

def check_info(filepath,target,key):
    with open(filepath, "r", ) as file:
        content = file.read().strip()
        sectors = content.split(f"--- {target} ---")
        for sector in sectors[1:]:
            if key.lower() in sector:
                for i in sector.splitlines():
                    if i.startswith(key):
                        value = i.split(":")[1].strip()
                        return value

def edit_info(filepath,edit,to):
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
        new_lines = []
        for line in lines:
            if line.startswith(f"{edit}"):
                ending = "\n" if line.endswith("\n") else ""
                new_lines.append(f"{edit}: {to}{ending}")
            else:
                new_lines.append(line)
        with open(filepath, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

def number_of_targets_values(filepath, targets_id, tag, keys):
    with open(filepath, "r", encoding="utf-8") as file:
        values = []
        row = []
        content = file.read()
        # split the dict form each other
        sectors = content.split(f"--- {tag} ---")
        # searching for the wanted sector
        for sector in sectors:
            lines = [line.strip() for line in sector.strip().splitlines() if line.strip()]
            for target in targets_id:
                amount = f"id: {target}"
                if amount in lines:
                    for filed in keys:
                        for line in lines:
                            if line.startswith(str(filed).lower()):
                                value = line.split(":")[1]
                                row.append(str(value).strip())
                    values.append(row.copy())
                    row.clear()
        return values

#return vehiles values from start point t to end point and must start more than 1 because 0 is "" and must be in list []
def vehicles_table(filepath,range,tag="tst",keys=["id","model"]):
    with open(filepath, "r", encoding="utf-8") as file:
        values=[]
        row=[]
        start = int(range[0])
        end = int(range[1])
        content = file.read()
        sectors = content.split(f"--- {tag} ---")
        for sector in sectors[start:end+1]:
            lines = [line.strip() for line in sector.strip().splitlines() if line.strip()]
            for field in keys:
                for line in lines:
                    if line.startswith(str(field).lower()):
                        row.append(line.split(":")[1].strip())
            values.append(row.copy())
            row.clear()
    return values

