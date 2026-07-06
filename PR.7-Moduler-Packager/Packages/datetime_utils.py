# ============================================
# Date & Time Utility Module
# Author : Prince Vaghasiya
# ============================================

from datetime import datetime
import time


# Display current date and time
def current_time():

    return datetime.now()


# Calculate difference between two dates
def get_dates():

    start_date = input("Enter Start Date (YYYY-MM-DD) : ")
    end_date = input("Enter End Date (YYYY-MM-DD) : ")

    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")

    return end - start


# Format current date and time
def format_date():

    current = datetime.now()

    print(f"\nCurrent Date & Time : {current}")

    date_format = input(
        "Enter Custom Format (Example: %d-%m-%Y %H:%M:%S) : "
    )

    return current.strftime(date_format)


# Simple stopwatch
def stop_watch():

    print("\n========== STOPWATCH ==========")
    input("Press Enter to Start...")

    start_time = time.time()

    input("Press Enter to Stop...")

    end_time = time.time()

    elapsed_time = round(end_time - start_time, 2)

    return elapsed_time


# Countdown timer
def countdown():

    seconds = int(input("Enter Countdown Time (Seconds) : "))

    print("\nCountdown Started...\n")

    while seconds > 0:

        print(f"Time Left : {seconds} sec")

        time.sleep(1)

        seconds -= 1

    print("\nTime's Up!")