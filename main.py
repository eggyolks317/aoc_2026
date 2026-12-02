import importlib
if __name__ == '__main__':
    print('this is yoko\'s advent of code solver')
    day = input('which day\'s solution do you want to see: ').strip()
    try:
        solution = importlib.import_module(f"day{day}")
        print(solution.result())
    except ModuleNotFoundError:
        print(f"day {day} is not ready yet!")

