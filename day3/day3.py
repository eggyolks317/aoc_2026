def get_coordinates(input_mtx):
    coordinates = set()

    for i, row in enumerate(input_mtx):
        for j, c in enumerate(row):
            if c == '#':
                coordinates.add((i, j))

    return coordinates



def p1_squares(coordinates):
    rows = {}

    for x, y in coordinates:
        rows.setdefault(x, []).append(y)

    count = 0

    for x, cols in rows.items():
        cols.sort()

        for i, y1 in enumerate(cols):
            for y2 in cols[i+1:]:
                diff = y2 - y1

                if ((x + diff, y1) in coordinates and
                    (x + diff, y2) in coordinates):
                    count += 1

    return count

def p2_squares(coordinates):
    count = 0
    seen = set()

    for x, y in coordinates:
        for x2, y2 in coordinates:
            if (x, y) == (x2, y2):
                continue

            dx, dy = x2 - x, y2 - y

            p3 = (x + dy, y - dx)
            p4 = (x2 + dy, y2 - dx)

            if p3 in coordinates and p4 in coordinates:
                square = tuple(sorted([(x, y), (x2, y2), p3, p4]))

                if square not in seen:
                    seen.add(square)
                    count += 1

    return count

def p1_wrapper(input_mtx):
    return p1_squares(get_coordinates(input_mtx))

def p2_wrapper(input_mtx):
    return p2_squares(get_coordinates(input_mtx))

input_txt = 'day3/input.txt'
p1_result = 0
p2_result = 0
with open(input_txt) as f:
    matrix = []
    for line in f:
        input_str = line.strip()
        row = []
        for c in input_str:
            row.append(c)
        matrix.append(row)
    p1_result = p1_wrapper(matrix)
    p2_result = p2_wrapper(matrix)

def result():
    print(f'puzzle one: {p1_result}')
    print(f'puzzle two: {p2_result}')


