import random

stream = "1278541263958935127665129"
print(len(stream))
print(stream)

k = 9 #no of digits

counts = [dict() for _ in range(k)]

for i in range(len(stream) - 1):
    cur = int(stream[i])
    nxt = int(stream[i+1])
    counts[cur-1][nxt] = counts[cur-1].get(nxt,0) + 1

prob = [dict() for _ in range(k)]

for c in range(k):
    total = sum(counts[c].values())
    if total > 0:
        for nxt,cou in counts[c].items():
            prob[c][nxt] = cou / total

def sample_next(cur,prob):
    
    dist = prob[cur-1]

    successors = []
    weight = []

    for nxt,p in dist.items():
        successors.append(nxt)
        weight.append(p)
    
    return random.choices(successors,weights=weight,k=1)[0]

cur = random.randint(1,9)
sequence = [cur]

for _ in range(24):
    nxt = sample_next(cur,prob)
    sequence.append(nxt)
    cur = nxt

text = ""
for d in sequence:
    text += str(d)
print("Generated:",text)
print(len(text))




