import heapq

def optimal_cost(cables: list[int]):
    heapq.heapify(cables)

    total_sum = 0
    steps = []

    while len(cables) > 1:
        c1 = heapq.heappop(cables)
        c2 = heapq.heappop(cables)
        cables_sum  = c1 + c2
        total_sum += cables_sum 
        steps.append((c1, c2, cables_sum))
        heapq.heappush(cables, cables_sum )

    return total_sum, steps


if __name__ == "__main__":
    cables = [8, 4, 6, 12] 
    total, steps = optimal_cost(cables)
    for i, (c1,c2,s) in enumerate(steps, start=1):
        print(f"{i}: {c1} + {c2} = {s}")
    print("Загальні мінімальні витрати:", total)
