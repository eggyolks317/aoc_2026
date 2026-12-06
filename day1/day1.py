input_txt = 'day1/input.txt'
dict = {}
with open(input_txt) as f:
    for line in f:
        input_str = line.strip()
        if input_str not in dict:
            dict[input_str] = 1
        else:
            dict[input_str] += 1

sorted_dict = sorted(dict.items(), key=lambda x:x[1], reverse=True)
top_3 = sorted_dict[:3]
top_3 = [x[0] for x in top_3]
p1_result = 1
for x in top_3:
    p1_result *= int(x)

least_3 = sorted_dict[-3:]
least_3 = [x[0] for x in least_3]
p2_result = 1
for x in least_3:
    p2_result *= int(x)

def result():
    print(f'puzzle one: {p1_result}')
    print(f'puzzle two: {p2_result}')