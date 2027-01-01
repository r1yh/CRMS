def leap_year(year):
   return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

def days_months(year: int,month: int):
    if month in (1,3,5,7,8,10,12):
        return 31
    elif month in (4,6,9,11):
        return 30
    if month == 2 and leap_year(year):
        return 29
    else:
        return 28

#equation
def next_date(duration, date_str="2026\\12\\31"):
    year_s, month_s, day_s = date_str.split("\\")
    Y = int(year_s)
    M = int(month_s)
    D = int(day_s)
    N = int(duration)

    a = (14 - M) // 12
    y = Y - a
    m = M + (12 * a) - 3

    j = (365 * y) + (y // 4) - (y // 100) + (y // 400) + (((153 * m) + 2) // 5) + (D - 1)
    Jn = N + j

    c = Jn // 146097
    r = Jn - (c * 146097)

    Yc = (r - (r // 1460) + (r // 36524) - (r // 146096)) // 365
    Dy = r - ((365 * Yc) + (Yc // 4) - (Yc // 100))
    mm = ((5 * Dy) + 2) // 153

    Dn = Dy - (((153 * mm) + 2) // 5) + 1
    Mn = mm + 3 - (12 * (mm // 10))
    Yn = Yc + (400 * c) + (mm // 10)

    return f"{Yn}\\{Mn}\\{Dn}"

def vaild_date(str_date,date="2026\\12\\31"):
    if len(str_date)!=10:
        return False,f"Please enter a valid date"

    y, m, d = date.split("\\")
    c_year, c_month, c_day = int(y), int(m), int(d)
    y, m, d = str_date.split("\\")
    year, month, day = int(y), int(m), int(d)

    #cheaking
    if len(y)!=4 or len(m)!=2 or len(d)!=2:
        return False,f"Please enter a valid date in YYYY\\MM\\DD format"
    elif month > 12 or month < 1:
        return False,f"Please enter a valid month"
    elif day > 31 or day < 1:
        return False,f"Please enter a valid day"
    elif day > days_months(year,month):
        return False,f"Please enter a valid day"
    elif (year,month,day)<(c_year,c_month,c_day):
        return False,f"Please enter a valid date"

    return True,str_date









statue , message = vaild_date("2027\\02\\31")
print(message)
