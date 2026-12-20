def GetScore():
  scores = []
  num_students = int(input("Enter number of students: "))
  for i in range(num_students):
    while True:
      score = float(input(f"Enter score for student {i + 1} (0-100): "))
      if 0 <= score <= 100:
        scores.append(score)
        break
      else:
        print("Invalid score! Please enter a value between 0 and 100.")
  return scores


def Total(scores):
  total = 0
  for s in scores:
    total += s
  return total


def Average(scores):
  if len(scores) == 0:
    return 0
  return Total(scores) / len(scores)


def Max(scores):
  return max(scores) if scores else 0


def Min(scores):
  return min(scores) if scores else 0


def Passed(scores):
  count = 0
  for s in scores:
    if s >= 50:
      count += 1
  return count


def Failed(scores):
  count = 0
  for s in scores:
    if s < 50:
      count += 1
  return count


# Main program with selection menu
scores = []

while True:
  print("\n--- Student Score Menu ---")
  print("1. To input students score")
  print("2. To display the number of students")
  print("3. To display Total score")
  print("4. To display Average score")
  print("5. To display Maximum score")
  print("6. To display Minimum score")
  print("7. To display Number of student who Passed the exam")
  print("8. To display Number of student who Failed the exam")
  print("9. Exit program")

  choice = input("Select menu (1-9): ")

  if choice == "1":
    scores = GetScore()
  elif choice == "9":
    print("Exiting program.")
    break
  elif not scores and choice in {"2", "3", "4", "5", "6", "7", "8"}:
    print("No scores entered yet. Please select option 1 first.")
  elif choice == "2":
    print("Number of students =", len(scores))
  elif choice == "3":
    print("Total score =", Total(scores))
  elif choice == "4":
    print("Average score =", Average(scores))
  elif choice == "5":
    print("Maximum score =", Max(scores))
  elif choice == "6":
    print("Minimum score =", Min(scores))
  elif choice == "7":
    print("Number of students Passed =", Passed(scores))
  elif choice == "8":
    print("Number of students Failed =", Failed(scores))
  else:
    print("Invalid choice! Please enter a number from 1 to 9.")

<a href="slide5.py">Go to Previous Page</a>
