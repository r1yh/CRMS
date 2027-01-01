"""PureUI: dependency-free terminal interface helpers."""
THEMES = {'dark': (45, 250), 'light': (25, 236), 'purple': (213, 250)}
_theme = 'dark'

def set_theme(name):
    global _theme
    if name not in THEMES:
        raise ValueError('Unknown theme')
    _theme = name

def color(text, code):
    return f'\033[38;5;{code}m{text}\033[0m'

def accent(text):
    return theme(text, THEMES[_theme][0])

def clear_screen():
    print('\033[2J\033[H', end='')

def window(title, lines=(), width=64):
    width = max(width, len(title)+4, 12)
    print(accent('┌'+'─'*(width-2)+'┐'))
    print(accent('│')+title.center(width-2)+accent('│'))
    print(accent('├'+'─'*(width-2)+'┤'))
    for line in lines:
        print(accent('│')+' '+str(line)[:width-4].ljust(width-4)+' '+accent('│'))
    print(accent('└'+'─'*(width-2)+'┘'))

def label(text):
    print(accent(text))

def button(number, text):
    print(accent(f'[{number}]')+' '+text)

def textbox(prompt):
    return input(accent(prompt+': '))

def menu(title, options):
    window(title, [f'[{i+1}] {item}' for i,item in enumerate(options)]+['[0] Exit / Back'])
    while True:
        choice = textbox('Select')
        if choice.isdecimal() and 0 <= int(choice) <= len(options):
            return int(choice)
        notification('Invalid option', 'error')

def table(headers, rows):
    rows = [list(map(str,row)) for row in rows]
    headers = list(map(str,headers))
    if not headers or any(len(row)!=len(headers) for row in rows):
        raise ValueError('Column count mismatch')
    widths = [max([len(h)]+[len(row[i]) for row in rows]) for i,h in enumerate(headers)]
    def rule(a,b,c):
        return accent(a+b.join('─'*(w+2) for w in widths)+c)
    def line(row):
        return accent('│')+accent('│').join(' '+v.ljust(w)+' ' for v,w in zip(row,widths))+accent('│')
    print(rule('┌','┬','┐')); print(line(headers)); print(rule('├','┼','┤'))
    for row in rows: print(line(row))
    print(rule('└','┴','┘'))

def progress_bar(value, total=100, width=30):
    ratio = max(0,min(1,value/total)) if total>0 else 0
    n = int(ratio*width)
    print(accent('█'*n) + theme('░' * (width - n), 240) + f' {ratio:.0%}')

def chart(data, width=25):
    maximum = max([0]+list(data.values()))
    size = max([0]+[len(str(k)) for k in data])
    for key,value in data.items():
        n = int(max(0,value)/maximum*width) if maximum else 0
        print(str(key).ljust(size)+'  '+accent('█'*n)+' '+str(value))

def notification(message, kind='success'):
    codes = {'success':82,'error':196,'warning':220,'info':45}
    print(theme(f'[{kind.upper()}] {message}', codes.get(kind, 45)))

def dashboard(title, metrics):
    window(title,[f'{key:<24} {value}' for key,value in metrics.items()])
