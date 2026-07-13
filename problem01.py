def calculate_total(orders):
    total = 0

    for qty in orders:
        if qty >= 0:   ####
            continue

        total += qty

    return total


orders = [5, -2, 10, 0, 3]

print(calculate_total(orders))