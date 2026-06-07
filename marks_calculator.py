# BUG 1 - RUNTIME ERROR
# Type   : RuntimeError (IndexError)
# Cause  : The code tried to access marks[5] in a loop, but an array of 5 items only goes from index 0 to 4.
# Fix    : Changed the loop range or index access to stay within bounds (0 to 4).


# BUGGY CODE (Runtime Error Example):
# marks = [85, 90, 78, 92, 88]
# for i in range(1, 6):
#     print(marks[i])  # Crashes with IndexError when i = 5



# BUG 2 - LOGICAL ERROR
# Type   : Logical Error
# Cause  : The average was calculated by dividing the total marks by a hardcoded wrong number (e.g., 4 or 6) instead of 5, producing an incorrect math result.
# Fix    : Divided the total marks by exactly 5 (the number of students).


# BUGGY CODE (Logical Error Example):
# total = 433
# average = total / 4  # Calculates wrong average because there are 5 students


# FIXED CODE (Final Working Program)


print("Student Marks Calculator")

marks = []
for i in range(5):
    while True:
        try:
            score = float(input(f"Enter marks for student {i+1}: "))
            if 0 <= score <= 100:  
                marks.append(score)
                break
            else:
                print("Please enter a valid mark between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numerical value.")

total_marks = sum(marks)
average_marks = total_marks / len(marks)
highest_mark = max(marks)
lowest_mark = min(marks)

print("\n--- PROGRAM OUTPUT ---")
print(f"1. Total Marks   : {total_marks}")
print(f"2. Average Marks : {average_marks:.2f}")
print(f"3. Highest Marks : {highest_mark}")
print(f"4. Lowest Marks  : {lowest_mark}")
