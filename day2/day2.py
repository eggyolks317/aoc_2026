# r o y g b v
def calculate_steps(a, b, ref=None):
    if ref is None:
        ref = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    if ref[a] >= ref[b]:
        return ref[b] - ref[a] + 6
    else:
        return ref[b] - ref[a]

def regenerate_inst(old):
    r = old.count('r')
    o = old.count('o')
    y = old.count('y')
    g = old.count('g')
    b = old.count('b')
    v = len(old) - r - o - g - b - y
    return r * 'r' + v * 'v' + b * 'b' + g * 'g' + y * 'y' + o * 'o'

input_txt = 'day2/input.txt'
p1_result = 0
p2_result = 0
with open(input_txt) as f:
    for line in f:
        input_str = line.strip()
        input_str = 'r' + input_str
        for i, c in enumerate(input_str):
            if i + 1 < len(input_str):
                p1_result += calculate_steps(c, input_str[i+1])
        p2_str = regenerate_inst(input_str)
        for i, c in enumerate(p2_str):
            if i + 1 < len(p2_str):
                p2_result += calculate_steps(c, p2_str[i + 1])

def result():
    print(f'puzzle one: {p1_result}')
    print(f'puzzle two: {p2_result}')


