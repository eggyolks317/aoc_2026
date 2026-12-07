import math

chars = ['r', 'o', 'y', 'g', 'b', 'v']
def get_instr(input_str):
    # print('start:', input_str)
    input_str = input_str.rstrip('?')
    instr = len(input_str)
    if len(input_str) == 0 or (len(set(input_str)) == 2 and '?' in input_str):
        # print(1)
        return 1
    for i in range(len(input_str)):
        substr = input_str[:i + 1]
        if '?' in substr:
            newsub = fill(substr, input_str[len(substr):])
            if newsub[0]:
                substr = str(newsub[1])
                input_str = str(newsub[2])
                if input_str.count(substr) == len(input_str) // len(substr):
                    # print('end:', substr)
                    return len(substr)
        else:
            fullstr = input_str[len(substr):]
            if len(fullstr) < len(substr):
                fullstr += '?' * (len(substr) - len(fullstr))
            if len(fullstr) % len(substr) != 0:
                fullstr += '?' * (len(fullstr) - len(fullstr) % len(substr))
            while True:
                redo = False
                for idx, char in enumerate(fullstr):
                    if char != substr[idx % len(substr)] and (char != '?' and substr[idx % len(substr)] != '?'):
                        break
                    elif char == '?':
                        fullstr = fullstr[:idx] + fullstr[idx:].replace('?', substr[idx % len(substr)], 1)
                    elif substr[idx % len(substr)] == '?':
                        substr = substr[:idx % len(substr)] + substr[idx % len(substr):].replace('?', fullstr[idx], 1)
                        redo = True
                if redo == False:
                    break
            if fullstr.count(substr) == len(fullstr) // len(substr):
                # print('end:', substr)
                instr = len(substr)
                break
    # print(instr)
    # print()
    return instr

def fill(substr, fullstr):
    # print('before replace', substr, fullstr)
    for idx, char in enumerate(substr):
        if char == '?' and idx <= len(fullstr)-1:
            substr = substr[:idx] + substr[idx:].replace('?', fullstr[idx], 1)
    # print('after sub replace', substr, fullstr)
    if len(fullstr) < len(substr):
        fullstr += '?' * (len(substr) - len(fullstr))
    while True:
        redo = False
        for idx, char in enumerate(fullstr):
            if char != substr[idx%len(substr)] and (char != '?' and substr[idx%len(substr)] != '?'):
                return False, substr, fullstr
            elif char == '?':
               fullstr = fullstr[:idx] + fullstr[idx:].replace('?', substr[idx%len(substr)], 1)
            elif substr[idx%len(substr)] == '?':
                substr = substr[:idx%len(substr)] + substr[idx%len(substr):].replace('?', fullstr[idx], 1)
                redo = True
        if redo == False:
            break
    # print('after full replace', substr, fullstr)
    return True, substr, fullstr


input_txt = 'day4/input.txt'
p1_result = 0
p2_result = 0
p2_str = ''
with open(input_txt) as f:
    matrix = []
    for line in f:
        input_str = line.strip()
        p1_result += (get_instr(input_str))
        p2_str += input_str
    p2_result = get_instr(p2_str)
def result():
    print(f'puzzle one: {p1_result}')
    print(f'puzzle two: {p2_result}')

