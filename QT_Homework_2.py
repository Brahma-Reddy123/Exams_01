# 1. Calculate the multiplication and sum of two numbers?
# Using example numbers a=7, b=5
a = 7
b = 5
product = a * b
summation = a + b
print("#1 - For a=", a, "b=", b)
print("Product:", product)
print("Sum:", summation)
print()

# 2. Create a string made of the first, middle and last character?
s = "Quality Thought"
first_char = s[0]
middle_char = s[len(s) // 2]
last_char = s[-1]
new_string = first_char + middle_char + last_char
print("#2 - Original string:", repr(s))
print("First char:", first_char)
print("Middle char:", middle_char)
print("Last char:", last_char)
print("New string (first+middle+last):", new_string)
print()

# 3. One half of 100 is 50. Use a variable to print out the number 50
half = 100 // 2  # integer division gives 50
# If you want a float: half_float = 100 / 2
print("#3 - One half of 100 is", half)
print()

# 4. Type these numbers after the equals sign for your myTotal variable:
# myTotal = 4 + 2 * 8
myTotal = 4 + 2 * 8
print("#4 - myTotal = 4 + 2 * 8 ->", myTotal)
# Explanation: multiplication has higher precedence than addition, so 2*8=16, then 4+16=20
print("Explanation: 2*8 =", 2 * 8, "then 4 + 16 =", myTotal)
print()

# 5. Floor division example: myTotal = 7 // 5
myTotal = 7 // 5
print("#5 - 7 // 5 ->", myTotal)
print("(Floor division returns integer quotient: 7/5 = 1.4 -> floor -> 1)")
print()

# 6. Use parentheses: myTotal = (8 + 2) * 10
myTotal = (8 + 2) * 10
print("#6 - (8 + 2) * 10 ->", myTotal)
print()

# 7. Without parentheses: myTotal = 8 + 2 * 10
myTotal = 8 + 2 * 10
print("#7 - 8 + 2 * 10 ->", myTotal)
print("Explanation: 2*10=20 then 8+20=28")
print()

# 8. Division with and without parentheses
myTotal1 = 8 + 10 / 2        # 10/2 = 5 => 8 + 5 = 13.0
myTotal2 = (8 + 10) / 2      # (8+10)=18 => 18/2 = 9.0
print("#8 - 8 + 10 / 2 ->", myTotal1)
print("#8 - (8 + 10) / 2 ->", myTotal2)
print()

# 9. Variables mixed with numbers
numberOne = 16
numberTwo = 4
answer1 = numberOne + numberTwo
answer2 = 10 * numberOne + (numberTwo + 20)
answer3 = numberOne + 20 + numberTwo - 10
print("#9 - numberOne=", numberOne, "numberTwo=", numberTwo)
print("answer = numberOne + numberTwo ->", answer1)
print("answer = 10 * numberOne + (numberTwo + 20) ->", answer2)
print("answer = numberOne + 20 + numberTwo - 10 ->", answer3)
print()

# 10. Concatenation of strings
FirstName = "Quality"
SecondName = "Thought"
full_name = FirstName + " " + SecondName
print("#10 - Full Name is:", full_name)

