# project to find square values of numbers in a range and separate even and odd squares

def square_filter(start, end):
    numbers = list(range(start, end + 1))
    squares = [n ** 2 for n in numbers]
    
    even_squares = [sq for sq in squares if sq % 2 == 0]
    odd_squares = [sq for sq in squares if sq % 2 != 0]
    
    print(f"Numbers: {numbers}")
    print(f"Square values: {squares}")
    print(f"Even square values: {even_squares}")
    print(f"Odd square values: {odd_squares}")

# taking input from user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# calling unction
square_filter(start, end)