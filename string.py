
word = "python"

print(len(word))
print(word[2])

# slice
print(word[2:4])
print(word[-4:-2])


word1 = "I love"
word2 = "python"
sentence = word1 + " " + word2
print(sentence)

a = 5
b = 10

sum = a + b

print("sum is {}".format(sum))
print("sum is {} & {} is {}".format(a, b, sum))

# idex based formating
print("sum is {1} & {0} is {2}".format(a, b, sum))

# value based formating
print("value of a = {a} & b = {b}".format(a=10, b=15))

print("language is {}". format("pyhton"))

# F-strings - Literal string interpolation

a = 20
b = 10

print(f"sum of {a} & {b} is {a + b}")