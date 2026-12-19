#Test Exercise 1 again using negative numbers as indices (which Python normally allows from the end of a list). Modify your code to reject negative numbers as valid subscripts by explicitly raising an IndexError exception whenever index < 0.
nums = [10, 22, 35, 48, 51, 64, 77, 83, 90, 99]

while True:
    user_input = input("Enter an index (or 'end' to quit): ").strip()
    if user_input.lower() == "end":
        break

    try:
        idx = int(user_input)
        if idx < 0:
            raise IndexError("Negative index not allowed.")
        print(nums[idx])
    except ValueError:
        print("Invalid input, enter an integer.")
    except IndexError:
        print("Index out of range.")
