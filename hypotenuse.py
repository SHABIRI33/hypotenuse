def calculate_hypotenuse(a:int|float, b:int|float) -> int|float:
    return(a**2 + b**2)**0.5
a  = float(input("enter side a:"))
b = float(input("enter side b:"))
hypotenuse  = calculate_hypotenuse(a,b)
print(f"hypotenuse is:{hypotenuse}")
calculate_hypotenuse(a,b)