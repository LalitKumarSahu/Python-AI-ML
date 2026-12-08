# list - mustable

marks = [23,45,67,89,25]

print(marks)
print(marks[2])
print(len(marks))

marks[2] = 50
print(marks)

# slice
print(marks[2:4])
print(marks[:4])
print(marks[2:])
print(marks[2:len(marks)])

# list methods
num = [1,2,3]
num.append(4)
print(num)
num.insert(2, 10)
print(num)
num.sort()
print(num)
num.sort(reverse=True)
print(num)

num.reverse()
print(num)

# loop in list

nums = [1,2,3,4]

for val in nums:
  print(val)

nums = [1,2,3,4,5,6,7,8]
x = 5
idx = 0

for val in nums:
  if(val == x):
    print(f"{x} found at idx={idx}")
    break
  idx += 1


