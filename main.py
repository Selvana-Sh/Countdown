import time

print("Welcome to countdown (the terminal version)")

# error handling, making sure user inputs the correct format
while True:
    user_input = input("Enter time (h:m:s): ")
    try:
        parts = user_input.split(":")
        if len(parts) != 3:
            raise ValueError
        h, m, s = map(int, parts)
        if not (0 <= m < 60 and 0 <= s < 60):
            raise ValueError
        break
    except ValueError:
        print("Invalid format! Please use h:m:s (e.g. 06:06:06)")

total_seconds = h * 3600 + m * 60 + s
for x in range(total_seconds, 0, -1):
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("Time's up!!!")