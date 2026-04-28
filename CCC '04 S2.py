n, r = [int(i) for i in input().split()]
global round_ranks
scores = {}
worst_ranks = {}
round_ranks = {}

def round_calc(scores):
    for k in scores.keys():
        rank = 1
        curr_score = scores[k]
        for v in scores.values():
            if v > curr_score:
                rank += 1
        round_ranks[k] = rank




for i in range(n):
    scores[i+1] = 0
    worst_ranks[i+1] = 1


for _ in range(r):
    p = [int(i) for i in input().split()]
    for i,j in enumerate(p):
        scores.update({i+1: scores[i+1]+j})
    round_calc(scores)
    for (k, v) in round_ranks.items():
        worst_ranks[k] = max(v, worst_ranks.get(k))


top_score = sorted(scores.values())[-1]
for i in range(n):
    if scores[i+1] == top_score:
        print(f"Yodeller {i+1} is the TopYodeller: score {top_score}, worst rank {worst_ranks[i+1]}")






