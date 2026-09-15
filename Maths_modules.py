import math
def is_palindrome(num):
     num = int(num)
     num = list(num)
     middle = len(num)//2
     first_half = num[:middle]
     second_half = num[middle:]
     if first_half == second_half:
          print("P")
     else:
          print("Oh nein")
     


#MODULE 4
def isprime():
     prime_list = []
     print("Thanks for choosing this module! Just input a number and we'll tell you if its prime or not!")
     n = int(input())
     divide_x = 0
     for i in range(n):
        divide_x = divide_x+1
        if n % divide_x == 0:
             prime_list.append(divide_x)
             print(divide_x)
        
     if len(prime_list) == 2:
          print("prime")
     else:
        print("Not prime")



#MODULE 3 
#I THINK THIS MODULE IS WRONG!!!!!!!!!!!!!!!!!!!!!!!!!!!1
def trigonometry():
     print("Hi there, thanks for choosing this module!")
     right = False
     ask = input("Is your triangle a right angled triangle?: ")
     if ask == "yes":
          right = True
     if right == True:
          print("Remember SOH, CAH, TOA - which one do you have to use?")
          which = input("Go on: ")
          if which == "SOH":
               opposite = int(input("Give me the length of your opposite side: "))
               hypotenuse = int(input("Give me the length of your hypotenuse: "))
            #sin(ans) = o/h
            #ans == sin(-1)(o/h)
               ans_trig = math.asin(opposite/hypotenuse)
               print("Your answer is:", ans_trig)

          elif which == "CAH":
                adjacent = int(input("Give me the length of your adjacent side: "))
                hypotenuse = int(input("Give me the length of your hypotenuse: "))
            #cos(ans) = a/h
            #ans == cos(-1)(o/h)
                ans_trig = math.acos(adjacent/hypotenuse)
                print("Your answer is:", ans_trig)

          elif which == "TOA":
                opposite = int(input("Give me the length of your opposite side: "))
                adjacent = int(input("Give me the length of your adjacent: "))
            #tan(ans) = o/a
            #ans == tan(-1)(o/a)
                ans_trig = math.atan(opposite/adjacent)
                print("Your answer is:", ans_trig)

     else:
          print("Sorry, This module cannot help, resstart")
               



#MODULE_2
def simultaneous_equations():
     print("Hi there! seems like you chose this module, make sure you enter the equation in the form:" \
     "x+y = int")
     first_eq = input("Enter your equation: ")
     first_equate = int(input("What does it equal to: "))
     second_eq = input("Enter your equation: ")
     second_equate = int(input("What does it equal to: "))
     if first_eq == "x+y" and second_eq == "x-y" or second_eq =="x+y" and first_eq == "x-y":
          d_ans = first_equate + second_equate
          ans = d_ans/2
          print("x=",ans)
          print("y=",first_equate-ans)



#MODULE_1
def find_HCF():
    #REMEMBER FIRST INPUT
    initial = []
    num1 = int(input("int: "))
    initial.append(num1)

    num2 = int(input("int: "))
    initial.append(num2)


    hcf  = []
    #FIND HIGHEST COMMON FACTOR
    num_divide = 1
    for i in range(num1):
        num_divide=num_divide+1

        if num1 % num_divide==0 and num2 % num_divide==0:
            num1 = num1/num_divide
            num2 = num2/num_divide
            hcf.append(int(num_divide))
            
        
            num_divide = 1
        
    print(math.prod(hcf))

    #FIND LCM BY MULTIPLYING THE 2 NUMS AND DIVIDING BY HCF
    print("This is the LCM:")
    print(math.prod(initial)/math.prod(hcf))

    #FINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISHFINISH

#Intro and ask
a = False
b = False
c = False
d = False
print("Hi, this is your ultimate maths helper!")

func = input("What would you like to do: " \
    "a) Find HCF " \
    "b) Find simultaneous equation "
    "c) Trigonometry "
    "d) Check if prime ")

if func == "a":
        a = True
elif func == "b":
        b = True
elif func == "c":
        c = True
elif func == "d":
        d = True
    
    

if a == True:
    find_HCF()

elif b == True:
     simultaneous_equations()

elif c == True:
     trigonometry()

elif d == True:
     isprime()