# Exercise 0: Example

# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.

# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()

# ------------------------------------
def check_letter():
  letter = 'B'  # change to test
  if(letter.lower() in['a','i','e','o','u']):
    print(f"The letter {letter} is a vowel.")

  elif(letter.lower().isalpha() and letter.lower()  not in['a','i','e','o','u']):
    print(f"The letter {letter} is a consonant.")

  else:
    print("Invalid input ")

    # your logic here

check_letter()

# ---------------------------------------------
def check_even_or_odd():
    num = 9  # change to test

    # your logic here
    if(num%2==0):
      print(f"{num} is even")
    else:
      print(f"{num} is odd")
check_even_or_odd()

# --------------------------------------
def check_temperature():
    temp_c = 20  # change to test

    # your logic here
    if(temp_c>=30):
      print("Hot Hot🔥🔥 Denis will love this weather")
    elif(temp_c>=15 and temp_c<=29):
      print("Warm")
    elif(temp_c<15):
      print("Cold❄️ ❄️")
    else:
      print("Invalid input")

check_temperature()

# ---------------------------------------------
def apply_discount():
    amount = 100.500  # change to test
    discount_rate = 0.10
    if(amount>=50):
      print(amount*discount_rate)
    # your logic here

apply_discount()

# ----------------------------------------------
def determine_time_of_day(num):
    hour = num  # 0-23, change to test

    # your logic here
    if(hour>23 or hour<0):
      print(" Invalid hour use 0-23")
    elif(hour>=5 and hour<=11):
      print(f"{num} is in Morning")
    elif(hour>=12 and hour<=16):
      print(f"{num} is in Afternoon")
    elif(hour>=17 and hour<=20):
      print(f"{num} is in Evening")
    else:
      print(f"{num} is in Night")
for num in range(24):
  determine_time_of_day(num)

# ----------------------------------
def check_grade():
    score = 79  # change to test

    # your logic here
    if(score>=90 and score<=100):
      print("A")
    elif(score>=80 and score<=89):
      print("B")
    elif(score>=70 and score<=79):
      print("C")
    elif(score>=60 and score<=69):
      print("D")
    elif(score<60 and score>=0):
      print("F")
    else:
      print("Invalid input. Write a number between 0 to 100")
      
check_grade()