# try - code me exception aane ki posibility ho
# except - particular expception ke liye check karte hai
# else - jab koi exception throw na ho

# try:
#    x = int(input("enter x: "))
#    ans = 10/x

# x = int(input("enter x: "))
# ans = 10/x
# print(f"ans = {ans}")

try:
    x = int(input("enter x: "))
    ans = 10/x
except ZeroDivisionError:
     print("Divide by 0 is not allowed")    

except ValueError:
     print(f"Invalid intput")     
else:     
    print(f"ans = {ans}")
finally:
     print("End of program")    

