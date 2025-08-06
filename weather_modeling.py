import math

def quadratic_solution(a, b, c):
    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        return "No real roots"
    root1 = (-b + math.sqrt(discriminant)) / (2*a)
    root2 = (-b - math.sqrt(discriminant)) / (2*a)
    return root1, root2

def read_coefficients(filename):
    try:
        with open(filename, 'r') as file:
            for line in file:
                a, b, c = map(float, line.split())
                roots = quadratic_solution(a, b, c)
                print(f"From file -> a={a}, b={b}, c={c} => Roots: {roots}")
    except Exception as e:
        print(f"Error reading file: {e}")

# Read from file
read_coefficients('input.txt')

# Take keyboard input
print("\nNow enter coefficients manually:")
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
roots = quadratic_solution(a, b, c)
print("Manual Input -> Roots:", roots)
