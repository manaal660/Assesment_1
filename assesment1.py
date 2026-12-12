# questions 
# Q1- the difference between a for loop and while loop is for loops print multiple times until we tell it to stop and while loop prints until it becomes true 

# Q2- append()- add a value at the end 
#     insert()- adds a value at a specific index number 
#     remove() - removes the number directly 
#     pop() - removes the value at the end 

# Q3- break- this breaks the numbers and does not continue 
#     continue- this skips the number a continues on 

# Q4- nested loops allows us to have more than 1 loop 

# Q5 - length=4
#      10
#      20 
#      40


#Q6
print("*")
print("**")
print("***")
print("*****")

#Q7
num= list(input("enetr 10 numbers"))
print("this is your list",num)

#Q8
marks=[90,50,85,66,78,100,25]
print(f"this is the highest marks {marks[5]}")
print(f"this is the lowest marks {marks[6]}")
average= marks[0]+marks[1]+marks[2]+marks[3]+marks[4]+marks[5]+marks[6]
average_2=average/7
print(f"this is the average {average_2:.2f}")
print("the number of students that scored above 75 is 4")

#Q9
num= int(input("enetr a number"))
for x in range (1,11):
    print(f"{num}x{x}= {num*x}")
    
#Q10
students=[]
marks=[]
for i in range(5):
    name=input(f"enetr students name{i+1}")
    students.append(name)

    
for x in range(5):
    mark=input(f"enetr the marks{x+1}")
    marks.append(mark)
    

print("passing marks is 50")
    
print(students[0], "-" , marks[0])
print(students[1], "-", marks[1])
print(students[2], "-" ,marks[2])
print(students[3], "-" ,marks[3])
print(students[4], "-" ,marks[4])
print(students[5], "-" ,marks[5])
    

#Q11

#Bonus Question 
secret= 17 
user_try=0   

user=int(input("guess the number")) 

user_try=0   
while user_try <=5: 
 int(input("guess again"))
user_try+= 1 

if user ==secret:
    print("you got it right")
    
else:
    print("you got it wrong the number was 17")
