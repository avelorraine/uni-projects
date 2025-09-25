def calculate_times_table(num):
    for i in range(1, num + 1):
        for j in range(1, num + 1):
            print(f"{i * j}\t", end="")
        print()

num = int(input("Enter a number between 3 and 15: "))
if 3 <= num <= 15:
    calculate_times_table(num)
else:
    print("Please enter a number between 3 and 15 inclusive.")
