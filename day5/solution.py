from functools import reduce

def bksp(value_str):
    return True, value_str[:len(value_str)-1] or '0'

def to_oct(value_str):
    ans = str(oct(int(value_str)))[2:]
    if len(ans) > 4:
        return False, value_str
    return True, ans

def mult_a(old_str, a):
    ans = str(int(old_str) * int(a))
    if len(ans) > 4:
        return False, old_str
    return True, ans

def div_a(old_str, a):
    return True, str(int(old_str) // int(a))

def a_to_b (old_str,a, b):
    if a not in old_str:
        return False, old_str
    return True, old_str.replace(a, b)

def a_ (old_str, a):
    if old_str == '0':
        return True, a
    if len(old_str) == 4:
        return False, old_str
    return True, old_str + a

def get_instr (input_str):
    instr = [i.strip('[').strip(']') for i in input_str.split(' ')]
    return instr

def press_btn(orig_str, instr):
    if instr[0].isdigit() and len(instr) == 1:
        return a_(orig_str, instr[0])
    elif instr[0] == '*':
        return mult_a(orig_str, instr[1])
    elif instr[0] == '/':
        return div_a(orig_str, instr[1])
    elif instr[0] == 'o':
        return to_oct(orig_str)
    elif instr[0] == 'b':
        return bksp(orig_str)
    return a_to_b(orig_str, instr[0], instr[3])

def p1_sol (instr):
    results = set()
    for s in instr:
        valid, first_result = press_btn('0', s)
        if valid:
            for i in instr:
                valid, temp_result = press_btn(first_result, i)
                results.add(int(temp_result))
                if valid:
                    for j in instr:
                        valid, final = press_btn(temp_result, j)
                        results.add(int(final))

    return reduce(lambda x, y: x+y, results)

def p2_sol(instr):
    results = set()
    for s in instr:
        new_set = dfs_press(instr, s)
        results |= new_set

    return reduce(lambda x, y: x + y, results)

def dfs_press(instr, i, r='0'):
    results = set()
    visited = set()
    next_instr_set = [(i, r)]
    while next_instr_set:
        i, r = next_instr_set.pop()
        state = (i, r)
        if state in visited:
            continue
        visited.add(state)

        valid, res = press_btn(r, i)
        results.add(int(res))

        if valid:
            for next_i in instr:
                if (next_i, res) not in visited:
                    next_instr_set.append((next_i, res))
    return results
input_txt = 'day5/input.txt'
p1_result = 0
p2_result = 0

with open(input_txt) as f:
    matrix = []
    for line in f:
        input_str = line.strip()
        instr = get_instr(input_str)
        p1_result = p1_sol(instr)
        p2_result = p2_sol(instr)
def result():
    print(f'puzzle one: {p1_result}')
    print(f'puzzle two: {p2_result}')

