rows = 9
 
for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    stars = "*" * i
    print(f"{spaces}{stars}  {stars}")