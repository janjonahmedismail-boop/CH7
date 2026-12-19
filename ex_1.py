#Create a list of 10 numbers. In a loop, prompt the user for a number, use it as an index into the list, and print the value at that index. Exit when the user enters 'end'. Gracefully handle both non-numeric input (ValueError) and out-of-range indices (IndexError).
nums = [10, 22, 35, 48, 51, 64, 77, 83, 90, 99]

while True:
    user_input = input("Enter an index (or 'end' to quit): ").strip()
    if user_input.lower() == "end":
        break

    try:
        idx = int(user_input)
        print(nums[idx])
    except ValueError:
        print("Invalid input, enter an integer.")
    except IndexError:
        print("Index out of range.")
