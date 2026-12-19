#Write a loop that prompts the user for integers and sums them up. Handle blank lines or non-integer inputs (ValueError) without crashing. Trap Ctrl+C (KeyboardInterrupt) with a friendly message, and trap Ctrl+D (Linux) / Ctrl+Z (Windows) (EOFError) to break out of the loop and print the final sum!
total = 0

while True:
    try:
        line = input("Enter an integer: ").strip()
        if not line:
            continue
        total += int(line)
    except ValueError:
        print("Not a valid integer, try again.")
    except KeyboardInterrupt:
        print("\nInterrupted! Still running, press Ctrl+D (or Ctrl+Z) to finish.")
    except EOFError:
        print("\nTotal:", total)
        break
