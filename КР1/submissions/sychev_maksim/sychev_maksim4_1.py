counts = {}
for word in input().split():
    for ch in word:
        counts[ch] = counts.get(ch, 0) + 1
most_common = max(counts, key=counts.get)
most_rare = min(counts, key=counts.get)
print("Самая частая буква:", most_common)
print("Самая редкая буква:", most_rare)
