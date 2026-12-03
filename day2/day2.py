# r o y g b v
def calculate_steps(a, b, ref=None):
    if ref is None:
        ref = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    if ref[a] >= ref[b]:
        return ref[b] - ref[a] + 6
    else:
        return ref[b] - ref[a]

input_txt = 'day2/day2.txt'
p1_result = 0
with open(input_txt) as f:
    for line in f:
        input_str = line.strip()
        input_str = 'r' + input_str
        for i, c in enumerate(input_str):
            if i + 1 < len(input_str):
                p1_result += calculate_steps(c, input_str[i+1])

print(p1_result)
def result():
    print(f'puzzle one: {p1_result}')
    # print(f'puzzle two: {p2_result}')


