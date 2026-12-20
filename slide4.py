def ScoreList():
    List = []
    for x in range(5):
        List.append(float(input('Enter Score = ')))
    return List

def TotalScore(Scores):
    Total = 0
    for score in Scores:
        Total += score
    return Total

print('Total Score = ', TotalScore(ScoreList()))

<a href="slide3.py">Go to Previous Page</a>
<a href="slide5.py">Go to Next Page</a>
