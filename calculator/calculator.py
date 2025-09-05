#import modules
import addition
import division
import subtraction
import multiplication
import modulus_division
operations = (
    "1. Addition \n",
    "2. Subtraction \n",
    "3. Division \n",
    "4. Multiplication \n",
    "5. Modulus_division \n"
)


#main function
if __name__ == "__main__":
    print(*operations)
    choice = int(input(" please select ur operation:"))
    if choice == 1:
        a, b = map(int, input().split())
        res = addition.add(a,b)
        print("sum of two numbers :" , res)
    elif choice == 2:
        a, b = map(int, input().split())
        res = subtraction.sub(a,b)
        print("sub of two numbers :" , res)
    elif choice == 3:
        a, b = map(int, input().split())
        res = division.div(a,b)
        print("div of two numbers :" , res)
    elif choice == 4:
        a, b = map(int, input().split())
        res = multiplication.mul(a,b)
        print("mul of two numbers :" , res)
    elif choice == 5:
        a, b = map(int, input().split())
        res = modulus_division.mod(a,b)
        print("mod  of two numbers :" , res)
    else:
        print("please select between 1-5")