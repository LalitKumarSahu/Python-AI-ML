# file operation, b-binary mode, t-text mode(eg:rb, rt, wb, wt)
# + = open disk file for update(r & w)
f = open("sample.txt", "r") # return karti hai file obj

data = f.read()
data = f.readline() # read line by line
print(data)
print(type(data))

# writing, truncates file first and writing from start
f = open("sample.txt", "w")

f.write("Text to override \n the complete data ")

# writing, appends at  end, write from end
f = open("sample.txt", "a") # append mode

f.write("New text being appended \n to the file")

 # create a new file & open for write
f = open("sample2.txt", "x")

f.write("somw random text")

f.close()

# + = open disk file for update(r & w)

f  = open("sample.txt", "r+")

f.write("123")
print(f.read())
f.close()

# With keyword - dont need to close file explicity

with open("sample.txt", "r") as f: # f is a file object
  print(f.read())

# Delete files 

import os

os.remove("sample2.txt")

# practice WORD Search
data = True
line = 1
with open("sample.txt", "r") as f:
  while data:
    data = f.readline()
    if("pyhton" in data):
      print(f"word found at line {line}")
      break

    print(data)
    line += 1

