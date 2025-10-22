#SIMPLE CALCULATOR USING SWITCH-CASE STATEMENT IN PYTHON
# (+ - * / // % **)

# PYTHON DON'T ALLOW SWITCH CASE TILL 3.9 VERSION
# FROM 3.10 VERSION PYTHON HAS STARTED SWITCH CASE BUT THE OPERATOR IS MATCH-CASE

# Step 1

print('=====SIMPLE CALCULATOR=========')

num1=float(input('enter 1st no'))
num2=float(input('enter 2nd no'))

print("Select Operation: + - * / // % **")
op=input('enter selection...')

#step 2

match op:
    case '+':
        result=num1+num2
        print(f" Result is: {num1}+{num2}={result}")
    case '-':
        result=num1-num2
        print(f" Result is: {num1}-{num2}={result}")
    case '*':
        result=num1*num2
        print(f" Result is: {num1}*{num2}={result}")
    case '/':
        if num2!=0:
                result=num1/num2
                print(f" Result is: {num1}+{num2}={result}")
        else:
             print("Error U cant divide by 0!!!!")
    case '%':
        if num2!=0:
                result=num1%num2
                print(f" Result is: {num1}%{num2}={result}")
        else:
             print("Error U cant divide by 0!!!!")
    case '**':
        result=num1**num2
        print(f" Result is: {num1}**{num2}={result}")
    case _:
        print('INVALID OPERATION... select from + - * / // % ** ')
    
print('---------calculator complete-------------')


'''
use of match-case(python 3.10 only)
invalid case is managed by _ instead of default
validation for 0 input
'''
    

