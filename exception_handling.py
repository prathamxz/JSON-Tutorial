a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

try:
    result = a/b
    print("Result is: ", result)
except Exception:
    print("An error occured division by zero is not allowed")
    try:
        a = int(input("Enter a number: "))
        b = int(input("Enter a number: ")) 
        result = a/b
        print("Result is: ", result)
    except:
        print("Error again")    

    finally:
        print("Resourse closed")

print("Execution ended")