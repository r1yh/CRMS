import TXT
import myui as ui
def email_login(target,value):
    email = TXT.check_info("login.txt", target, "email")
    if value == email:
        return True
    else:
        return False

def password_login(target,value):
    password = TXT.check_info("login.txt", target, "password")
    if value == password:
        return True
    else:
         return False

def rental_officer(path):
    while True:
        ui.clear()
        ui.add_path(path)
        ui.show_path()
        service = ui.menu(60, ["CREAT", "EXIT"], "RENTAL OFFICER")
        if service == 1:
            ui.clear()
            #loop
            status, selected_vehicle = ui.vechiles(["ID", "MODEL", "YEAR", "GEAR", "SEATS", "STATUS", "RM/DAY"])
            if status:
                ui.add_path("BOOKING")
                ui.clear()
                ui.vechiles_rental(selected_vehicle, "BOOKING")
        elif service == 2:
            ui.back_path(2)
            return

def main():
    while True:
        ui.clear()
        service = ui.menu(60,["ADMIN","RENTAL OFFICER","FINANCE OFFICER","MAINTENANCE OFFICER","CUSTOMER","CHANGE THEME","EXIT"],"CAR RENTAL SYSTEM")
        ui.clear()
        if service == 1:
            ui.add_path("CONTROL")
            ui.login("ADMIN","admin","LOGIN",email_login,password_login)
            input(ui.inline(" Press enter to continue "))
            continue
        elif service == 2:
            ui.add_path("CONTROL")
            ui.login("RENTAL OFFICER","rental","LOGIN",email_login,password_login)
            input(ui.inline(" Press enter to continue "))
            ui.add_path("CONTROL")
            rental_officer("RENTAL OFFICER")
            continue
        elif service == 3:
            ui.add_path("CONTROL")
            ui.login("FINANCE OFFICER","finance","LOGIN",email_login,password_login)
            input(ui.inline(" Press enter to continue "))
        elif service == 4:
            ui.add_path("CONTROL")
            ui.login("MAINTENANCE OFFICER","maintenance","LOGIN",email_login,password_login)
            input(ui.inline(" Press enter to continue "))
        elif service == 5:
            pass
        elif service == 6:
            ui.add_path("CONTROL")
            ui.change_theme()
        elif service == 7:
            return


if __name__ == "__main__":
    main()