# Stefano Tamayo
# CMP-131
# Week 10
# Lab 1
# Employee Days Out
# 12/11/26


def get_number_of_employees():
    while True:
        emp = int(input("Enter the number of employees: "))
        if emp >= 1:
            return emp
        print("Error: Enter 1 or more.")


def get_total_days_absent(emp):
    total = 0
    for i in range(emp):
        while True:
            days = int(input("Days missed for Employee " + str(i + 1) + ": "))
            if days >= 0:
                total = total + days
                break
            print("Error: Days cannot be negative.")
    return total


def calculate_average_days_absent(emp, total):
    return total / emp


def main():
    print("Employee Absence Calculator")
    print()

    emp = get_number_of_employees()
    total = get_total_days_absent(emp)
    avg = calculate_average_days_absent(emp, total)

    print()
    print("EMPLOYEE ABSENCE SUMMARY")
    print("Number of employees: " + str(emp))
    print("Total days absent: " + str(total))
    print("Average days per employee: " + format(avg, ".2f"))


main()