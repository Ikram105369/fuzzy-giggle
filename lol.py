a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

print("Before swapping:")
print("a =", a, "b =", b, "c =", c, "d =", d)

temp = a
a = b
b = c
c = d
d = temp

print("After swapping:")
print("a =", a, "b =", b, "c =", c, "d =", d)
