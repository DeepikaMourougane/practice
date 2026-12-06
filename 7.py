p = int(input())
n = int(input())
words = input().split()
seen = []
longest = words[0]
lost = False
for i in range(n):
    word = words[i]
    w = word.lower()
    player = (i % p) + 1
    if len(word) < 3:
        print("Player", player, "loses at turn",
              i+1, ": TOO SHORT")
        lost = True
        break
    if i > 0 and w[0] != words[i-1][-1].lower():
        print("Player", player, "loses at turn",
              i+1, ": WRONG START")
        lost = True
        break
    if w in seen:
        print("Player", player, "loses at turn",
              i+1, ": REPEATED")
        lost = True
        break
    seen.append(w)
    if len(word) > len(longest):
        longest = word
if not lost:
    print("No one lost. Longest word:", longest)