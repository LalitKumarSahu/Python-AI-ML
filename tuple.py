# touple - immutable sequnce of values
tup = (1,2,3,4,5)

print(tup)
print(tup[2])
print(len(tup))
print(type(tup))

# tup = (1) - expression, so use this type (1,)

tup = (1)
print(type(tup)) #int

tup = (1,)
print(type(tup)) #tuple

tup = ("abc")
print(type(tup)) #str

tup = ("abc",)
print(type(tup)) #tup

tup = (1,2,3,4,5)
sum = 0
for val in tup:
  sum += val
  print(f"sum of vals is {sum}")

# tuples method
tup = (1,2,3,4,5,6,7)

print(tup.index(2))
print(tup.count(2))