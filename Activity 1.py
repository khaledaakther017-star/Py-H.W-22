tup1 = (4, 3, 2, 2, -1, 18)
tup2 = (2, 4, 8, 8, 3, 2, 9)

product_1 = 1
for i in tup1:
    product_1 *= i

product_2 = 1
for i in tup2:
    product_2 *= i

print("The first product is: ", product_1)
print("The second product is: ", product_2)