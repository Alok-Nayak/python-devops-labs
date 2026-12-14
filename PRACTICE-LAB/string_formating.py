def print_formatted(number):
    space = len(bin(number)[2:])
    for i in range(1, number+1):
        octal= (oct(i)[2:])
        hexad=(hex(i)[2:].upper())
        binar=(bin(i)[2:])
        print(f"{i:>{space}} {octal:>{space}} {hexad:>{space}} {binar:>{space}}")

if __name__ == '__main__':
    n = int(input("Enter the integer:  "))
    print_formatted(n)