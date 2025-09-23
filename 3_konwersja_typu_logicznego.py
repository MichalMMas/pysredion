options = ['load data', 'export data', 'analyze & predict']

def DisplayOptions():
    line = input("1 - load data \n2 - export data\n3 - analyze & predict\nSelect option above or press enter to exit: ")
    return line

choice = 'x'
while(choice):
    choice = DisplayOptions()
    if choice:
        try:
            choice_num = int(choice) - 1
            print()
            print(options[choice_num])
            print()
        except IndexError:
            print()
            print("Input should be number 1-3")
            print()
        except ValueError:
            print()
            print("Input should be a number")
            print()
print("End of the program")
