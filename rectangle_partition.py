# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

w, h, count_x, count_y = map(int, input().split())

# Measurements on the width (x-axis), plus the outer boundaries 0 and w
x_cuts = [0] + [int(i) for i in input().split()] + [w]

# Measurements on the height (y-axis), plus the outer boundaries 0 and h
y_cuts = [0] + [int(i) for i in input().split()] + [h]

x_lengths = {}
for i in range(len(x_cuts) - 1):
    for j in range(i + 1, len(x_cuts)):
        if x_cuts[j] - x_cuts[i] not in x_lengths:
            x_lengths[x_cuts[j] - x_cuts[i]] = 1
        else:
            x_lengths[x_cuts[j] - x_cuts[i]] += 1

y_lengths = {}
for i in range(len(y_cuts) - 1):
    for j in range(i + 1, len(y_cuts)):
        if y_cuts[j] - y_cuts[i] not in y_lengths:
            y_lengths[y_cuts[j] - y_cuts[i]] = 1
        else:
            y_lengths[y_cuts[j] - y_cuts[i]] += 1


nr_squares = 0
for width in x_lengths:
    if width in y_lengths:
        nr_squares += x_lengths[width] * y_lengths[width]
# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

print(nr_squares)
