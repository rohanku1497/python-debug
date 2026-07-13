def calculate_average(marks):
    total = 0
    count = 0

    for mark in marks:

        if mark < 0 or mark > 100:
            continue

        total += mark
        count += 1

    return total / count


marks = [90, 80, 105, -10]

print(calculate_average(marks))