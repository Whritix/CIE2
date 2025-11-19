import sys
if len(sys.argv) == 3:
    script_name = sys.argv[0]
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])
else:
    num1 = 4
    num2 = 3

sum_result = num1 + num2
product_result = num1 * num2
difference_result = num1 - num2

print("Sum:", sum_result)
print("Product:", product_result)
print("Difference:", difference_result)
