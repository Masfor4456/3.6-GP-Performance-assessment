# Function One
def functionOne():
    print("My student ID is MasFor4456")


# Function Two
def functionTwo():
    firstNumber = float(input("Enter the first number: "))
    secondNumber = float(input("Enter the second number: "))
    sumValue = firstNumber + secondNumber
    print("The sum of", firstNumber, "and", secondNumber, "is", sumValue)
    return sumValue


# Function Three
def functionThree(sumValue):
    if sumValue > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")
    return 4456



# Main function
def main():
    functionOne()                                                     # Calls functionOne() to display the Student ID.
    sumValue = functionTwo()                                          # Calls functionTwo() and stores its returned sum.
    studentIdNumber = functionThree(sumValue)                         # Passes the sum to functionThree() and stores its return value.
    print("functionThree returned the value of", studentIdNumber)     # Displays the value returned by functionThree().


# Calls main() to start the program.
main()
