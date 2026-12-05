def hello():
  print("hello")
hello()  

def sum(a, b):
  s = a+b
  return s
ans = sum(5,10)
print(ans)

# type of fxn - built in and user defined

# lambda fxn - lambda a,b,c : a+b+c(expression)

sum = lambda a,b: a+b
print(sum(4,5))

#  waf of fact of n

def calc_fact(n):

  fact = 1
  for i in range(1, n+1):
    fact = fact * i
    return fact
  
n = int(input("enter n:"))
print(calc_fact(n))  