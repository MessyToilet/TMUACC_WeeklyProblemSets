n = int(input())
# convert n string inputs -> n list of chars -> n list of ints
scores = [list(map(int, input().split())) for _ in range(n)]

wins = [0] * n

# traverse upper half of triangle skipping diagonal
for i in range(n):
    for j in range(i + 1, n):
        if scores[i][j] > scores[j][i]:
            wins[i] += 1
        else:
            wins[j] += 1

# count to n when, find max, return maxes count
winner = max(range(n), key=lambda cow: wins[cow]) + 1
print(winner)
