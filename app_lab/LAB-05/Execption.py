
# try:
#     print(x)
# except:
#     print("An exception occured")

#-----------------------------

# try:
#     a=int(input("A="))
#     b=int(input("B="))
#     print(a/b)  #1. give value for B as 0 & 2. Give float value to A 

# except ValueError:
#     print("Enter valid int value")

# except ZeroDivisionError:
#     print("Value of the denominator should not be zero")
  

#-----------------------------

# try:
#     print(x)
# except NameError:
#     print("Varible x is not defined")

# except:
#     print("Something went wrong")

#-----------------------------

# try:
#     a=int(input("A="))
#     b=int(input("B="))
#     print(a/b)  

# except (ValueError, ZeroDivisionError) as error:
#     print("Error: ",error)

#--------------------------------

# try:
#     print("hello")
# except:
#     print("Something went wrong")
# else:
#     print("Nothing went wrong")

#--------------------------------

# try:
#     f=open("student.txt","w")
#     try:
#         f.write("Lorem Ipsum")
#     except:
#         print("Something went wrong while writing the file")
#     finally:
#         f.close()

# except:
#     print("Something went wrong while opening the file")

#----------------------------------

# age=int(input("Ente the age: "))
# if age<0:
#     raise ValueError("Age cannot be less than 0")
# print("Age: ", age)

#----------------------------------

# marks=int(input("Ente the marks: "))
# if marks<0 or marks>100:
#     raise ValueError("Verify the marks")
# print("Marks: ", marks)

#----------------------------------

# def avg(marks):
#     assert len(marks)>0, "Marks cannot be empty"
#     return sum(marks)/len(marks)

# marks=[58,78,20,30,78]
# print("Avg: ", avg(marks))

#---------------------------------------

class InvalidMark(Exception):
    pass

marks=int(input("Enter the marks:"))

try:
    if marks<0 or marks>100:
        raise InvalidMark("Enter valid marks")
    print("Marks: ", marks)

except InvalidMark as error:
    print("Error: ",error)