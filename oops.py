# class - blueprint of class, property and behavior or method
# obj - instance of class
class Student:
  subject = "python"  # subject - these are property or attribute
  college = "ABC"
  year = "4th year"
  def fun():
    print("/...")

stu1 = Student()
stu2 = Student() 
print(stu1.subject, stu1.college, stu1.year)
print(stu2.subject, stu2.college, stu2.year)

# constructor ->  _init_method(initialize our object)
# init method called automaticaly when we create a object
# self - current instance of class

class Student1:
  def __init__(self, name, cgpa):
    print("constructor was called..")
    self.name = name
    self.cgpa = cgpa

  def get_cgpa(self):
    return self.cgpa 

stu3 = Student1("klln",5)
stu4 = Student1("sndokas",8)
stu5 = Student1("visal",9)


print(stu3.name)
print(stu4.name)
print(stu5.name)
print(stu3.get_cgpa())
print(stu4.get_cgpa())
print(stu5.get_cgpa())

# constructor type 
# default - only 1 parameter (self)
# parameterized - (self,a,b,c)


# Attributes - class & instance
# class attribute - belong to class(comman)
# instance attribute - belong to object(unique)

# class and instance attribute eg

class Students:
  college_name = "ABC college" # class attribute

  def __init__(self, name, gpa):
    self.name = name  #instance attribute
    self.gpa = gpa

stu1 = Students("Rahul", 9.2)

print(stu1.name, stu1.gpa)

# class attribute ko class name ya obj dono se access kar sakte hai

print(stu1.college_name)
print(Students.college_name)

# jab dono attribute same honge class and instance to instance ki higher priority hogi
# eg PI = 3.1 in both class and instance

class Students:
  college_name = "ABC college" 
  PI = 3.1

  def __init__(self, name, gpa):
    self.name = name  
    self.gpa = gpa
    self.PI = 3.14

stu1 = Students("Rahul", 9.2)

print(stu1.name, stu1.gpa)
print(stu1.PI)  #instance Atr val
print(Students.PI) # class Atr val

# ---Methods--instance, class, static 
# instance method - 1st parameter self, access class & instance attribute

# class method - 1st parameter cls, access only class attribute, decorator (@classmethod)

# static method - no compulsory parm, neither class neither instance attribute access, @staticmethod
class Laptop:
  storage_type="ssd"

  def __init__(self, RAM,storage):
    self.RAM = RAM
    self.storage = storage

  @classmethod
  def get_storage_type(cls):
    print(f"storage type = {cls.storage_type}")  

  def get_info(self): # instance method
    print(f"laptop has {self.RAM} RAM & {self.storage} {self.storage_type}")

  @staticmethod
  def calc_discount(price, discount):
    final_price = price - (discount * price/100)
    print(f"discounted price = {final_price}")
l1 = Laptop("16gb", "512gb")  
l2 = Laptop("8gb", "256gb")  
l1.get_info()

l1.calc_discount(40000, 10)

# practice - Product store
# design & create an online store for Product(name,price)
# Track total products being created
# Create a static method to calculate discount on each product based on a % parameter.


class Product:
  count = 0
  def __init__(self, name, price):
    self.name = name
    self.price = price
    Product.count +=1

  def get_info(self): #instance method
    print(f"price of {self.name} is {self.price}")

  @classmethod
  def get_count(cls):
    print(f"total products in store = {cls.count}")  

  @staticmethod
  def calc_discount(price, discount):
    print(f"discounted price = {price - (price * discount/100)}")


p1 = Product("phone", 10000)
p2 = Product("laptop", 50000)
p3 = Product("pen", 10)

p1.get_info()
Product.get_count()
p1.calc_discount(10000, 12)

# OOPS Pillar
# public - class inside, outside] everywhere access
# protected - class + subclass
# private - inside the class  (getter and setter used for access outside the class)
# encapsulation - wrapping data & function into a single unit, data hide

class BankAccount:
  def __init__(self, name, balance):
    self.name = name
    self._balance = balance #protected
    self.__balance = balance #private
  def get_balance(self): #getter
      return self.__balance
  def set_balance(self, newBalance): #setter
      self.__balance = newBalance

acc1 = BankAccount("Rahul Kumar", 10000)
print(acc1.name,acc1._balance)


acc1.set_balance(200000)
print(acc1.name,acc1._balance)


# inheritance - ek class ki prop & method jab dusri class access kare

class Employee:
  start_time = "10am"
  end_time = "6pm"

class Teacher(Employee):
  def __init__(self, subject):
    self.subject = subject

  def change_time(self, new_end_time):
    self.end_time = new_end_time  

t1 = Teacher("Math")
t1.change_time("5pm")
print(t1.subject, t1.start_time, t1.end_time)    

# jish attribute ko private rakhna chahte hai aur subclass ko access dena chahte hai to ushe proctected banayenge

# attribute ko private rakhna chahte hai aur but sub class ko access nhi dena chahte unko ham private bana denge


# multi level inheritance - class A ka Atr class B ke pass, class B ka class C..

class Employee:
  start_time = "10am"
  end_time = "6pm"

class AdminStaff(Employee):
  def __init__(self, role):
    self.role = role  

class Accountant(AdminStaff):
  def __init__(self, salary, role):
         super().__init__(role)
         self.salary = salary

acc1 = Accountant(25000, "CA")
print(acc1.role, acc1.salary, acc1.start_time,acc1.end_time)

# multiple inheritance - class a, class b->class c access both a & b

class Teacher:
  def __init__(self, salary):
    self.salary = salary

class Student:
  def __init__(self, gpa):
    self.gpa = gpa

class TA(Teacher, Student):
  def __init__(self, salary, gpa, name):
      super().__init__(salary)
      Student.__init__(self,gpa)
      self.name = name

ta1 = TA(15000, 9.2, "Lalit")
print(ta1.name, ta1.gpa, ta1.salary)      


# Abstract - hiding internal details and showing only essential features
# diff btw data hiding and abstaract - data hidining (access specify karte hai kon sha data public, private, proctected rhega)

# abstract - kon sha data hide hoga aur kon sha data show karna hai

# abstract class she khud ki koi instance and object create nhi karte
# per in class she dusre class create karte hai

# abstract class ka koi implementation nhi hota, ye aise method hote hai jo inheritance ke bad child class me implementation hota hai

from abc import ABC, abstractmethod

class Animal(ABC):
  @abstractmethod
  def make_sound(self):
      pass

class Lion(Animal):
  def make_sound(self):
      print("Roar!")

class Cow(Animal):
  def make_sound(self):
      print("Moo!")

lion = Lion()
lion.make_sound()      

cow = Cow()
cow.make_sound()    

# Polymorphism - multiple fxn - same name
# fxn overriding-redefine the fxn in child class
class Employee:
  def get_designation(self):
    print("designation = Employee")

class Teacher(Employee):
  def get_designation(self):
    print("designation = Teacher")

t1 = Teacher()
t1.get_designation()

# Duck typing - dono class diff hogi but fxn same rhega
class Teacher():
  def get_designation(self):
    print("designation = Teacher")

class Accountant():
  def get_designation(self):
    print("designation = Teacher")

t1 = Teacher()
t1.get_designation()

acc = Accountant()
acc.get_designation()