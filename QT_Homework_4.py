#1
x,y=10,5
x,y=y,x
print("After swapping:",x,y)

#2
int_num=3
float_num=2.5
complex_num=2+3j
print(type(int_num),type(float_num),type(complex_num))

#3
x=6; y=2
print(x**y)  # 36
print(x//y)  # 3

#4
a=4; b=11
print(a|b)   # 15
print(a>>2)  # 1

#5
# x = y += 2 would cause SyntaxError in Python
print("SyntaxError")

#6
print(2*3**3*4)  # 216

#7
print(10-4*2)  # 2

#8
print(-18//4)  # -5

#9
x=10; y=50
if x**2>100 and y<100:
    print(x,y)
# Condition false -> nothing printed

#10
x=100; y=50
print(x and y)  # 50

#11
print(type(range(5)))  # <class 'range'>

#12
print(type(10))  # <class 'int'>

