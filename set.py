# set - collection of unique elem, immutable, un-ordered

s = {1,2,2,3}
print(s)
print(len(s))

s.add(5)
print(s)

# empty set

empty_set = set()
print(type(empty_set()))

s.remove(5)
s.clear()
s.pop() # remove random val

# union = all unique element
# intersection = comman elm

s1 = {1,2,3,4,5}
s2={4,5,8,9,10}
print(s1.union(s1))
print(s1.intersection(s2))

