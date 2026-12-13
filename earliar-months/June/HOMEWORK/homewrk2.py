while True:
    celsius = float(input("Enter temp in Celsius: "))

    fahrenheit = (celsius * 9/5) + 32

    print(f"That is {fahrenheit} degrees Fahrenheit ")

    again = input("Convert again? ")

    if again == "no":
        print("bye")
        break