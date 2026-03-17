import random 



print("\nWelcome to the Random Words Generator! To exit this program simply press Ctrl-C")


while True:
  try:
    ans = input("How many random words do you want?\n1. Three\n2. Four\n3. Five\n")
    letters = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")

    if ans.isdigit() and ans == "1":
      a = [
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)]
      ]
      print(f"Random words: {"".join(a[0])} {"".join(a[1])} {"".join(a[2])}\n")

    elif ans.isdigit() and ans == "2":
      a = [
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)]
      ]
      print(f"Random words: {"".join(a[0])} {"".join(a[1])} {"".join(a[2])} {"".join(a[3])}\n")
    elif ans.isdigit() and ans == "3":
      a = [
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)],
        [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)]
      ]
      print(f"Random words: {"".join(a[0])} {"".join(a[1])} {"".join(a[2])} {"".join(a[3])} {"".join(a[4])}\n")
    else:
      print("\nInvalid choice")
  except KeyboardInterrupt:
    print("\nGoodbye")
    break
