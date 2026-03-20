# Binary Calculator

# This program performs basic binary calculations: addition, subtraction, multiplication, and division

def binary_addition(bin1, bin2):
    return bin(int(bin1, 2) + int(bin2, 2))[2:]


def binary_subtraction(bin1, bin2):
    return bin(int(bin1, 2) - int(bin2, 2))[2:]


def binary_multiplication(bin1, bin2):
    return bin(int(bin1, 2) * int(bin2, 2))[2:]


def binary_division(bin1, bin2):
    return bin(int(bin1, 2) // int(bin2, 2))[2:]


# Example usage
if __name__ == '__main__':
    b1 = '1010'  # Binary for 10
    b2 = '1100'  # Binary for 12
    print(f'Addition: {b1} + {b2} = {binary_addition(b1, b2)}')
    print(f'Subtraction: {b1} - {b2} = {binary_subtraction(b1, b2)}')
    print(f'Multiplication: {b1} * {b2} = {binary_multiplication(b1, b2)}')
    print(f'Division: {b1} / {b2} = {binary_division(b1, b2)}')
