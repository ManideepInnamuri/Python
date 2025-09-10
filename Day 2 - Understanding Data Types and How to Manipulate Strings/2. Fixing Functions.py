# len(12345) throws Error as it expects String
len("12345") 


# identify data type
type("Hello")

print(f"Hello Data type is: {type("Hello")}")
print(f"123 Data type is: {type(123)}")
print(f"123.1 Data type is: {type(123.1)}")
print(f"Hello Data type is: {type("Hello")}")
print(f"True Data type is:{type(True)}")

# type Conversion/Casting
# convert "123" into Number
print("123"+"456")
print(int("123")+int(456))

#returns error as abc cannot be converted to Number
# print(int("abc")+int(456)) 

print("Number of Letters in your name: "+ str(len(input("Enter your Name:"))))
print(f"Number of Letters in your name: {len(input("Enter your Name:"))}")
