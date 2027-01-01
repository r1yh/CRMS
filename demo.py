import pureui as ui

records = [['001','Alex','Active'],['002','Sara','Pending'],['003','John','Active']]

def main():
    while True:
        ui.clear_screen()
        active = sum(row[2]=='Active' for row in records)
        ui.dashboard('STUDENT MANAGEMENT SYSTEM', {'Total students':len(records),'Active':active,'Pending':len(records)-active})
        choice = ui.menu('CONTROL PANEL',['View students','Add student','Statistics','Change theme'])
        if choice == 0:
            ui.notification('Goodbye!', 'info'); break
        if choice == 1:
            ui.table(['ID','Name','Status'],records)
        elif choice == 2:
            name = ui.textbox('Student name').strip()
            if name:
                records.append([str(len(records)+1).zfill(3),name,'Active'])
                ui.notification('Student added')
            else:
                ui.notification('Name is required','error')
        elif choice == 3:
            ui.label('STUDENT STATISTICS')
            ui.chart({'Active':active,'Pending':len(records)-active})
            ui.progress_bar(active,len(records))
        elif choice == 4:
            theme = ui.menu('THEMES',['Dark','Light','Purple'])
            if theme: ui.set_theme(['dark','light','purple'][theme-1])
        input('\nPress Enter to continue...')

if __name__ == '__main__':
    main()
