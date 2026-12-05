count = 1

while (count <= 5):
  print("Hellow world")
  count+=1

i = 1
while(i <=5 ):
  print(i)
  i+=1  

n = int(input("enter n : "))

i = 1

while( i <= 10):
  print(n * i)
  i+=1

string = "hello"

# in => membership operator

for var in string:
  print(var)

if 'o' in string:
  print("o is exist in string");  

for i in range(5):
     print(i)

word = "artificial intelligence"
count = 0
for ch in word:
   if (ch == 'i'):
      count +=1
print("count of i =", count)      

words = "artificial"
ans = 0
for ch in words:
   if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'):
      ans += 1
print("vowel count : ", ans)     

for i in range(5):
   print(i)
for i in range(1, 6):
   print(i)   

for i in range(1,10,2):
   print(i)   

n = int(input("Enter number: "))
sum = 0   
for i in range(1, n+1):
   sum +=i
print("sum =", sum)