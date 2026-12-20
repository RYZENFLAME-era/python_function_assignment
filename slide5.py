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

# Main program
scores = GetScore()
print("Total Score =", Total(scores))
print("Average Score =", Average(scores))
print("Maximum Score =", Max(scores))
print("Minimum Score =", Min(scores))
print("Passed =", Passed(scores))
print("Failed =", Failed(scores))

<a href="slide4.py">Go to Previous Page</a>
<a href="slide6.py">Go to Next Page</a>
