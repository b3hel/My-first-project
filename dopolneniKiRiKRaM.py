num = [8, 12, 10, 14]

max_odd = None

for n in num:
    if n % 2 != 0:
        if max_odd is None or n > max_odd:
            max_odd = n

    if max_odd is not None:
        print(f"Max ODD = {max_odd}")
    else:
        print(" Max ODD = 0")        