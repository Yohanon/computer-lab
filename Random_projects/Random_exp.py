d = {
    1:"January",
    2:"February",
    3:"March",
    4:"April",
    5:"May",
    6:"June",
    7:"July",
    8:"Augest",
    9:"September",
    10:"October",
    11:"November",
    12:"December"
}
while True:
    a = int(input("Enter the month number: "))
    if 13 > a > 0:
        print(f"Month: {d.get(a)}")
        break
    else:
        print("Please enter a valid number")