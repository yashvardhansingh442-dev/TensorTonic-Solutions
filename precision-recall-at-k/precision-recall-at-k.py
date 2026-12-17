def precision_recall_at_k(recommended, relevant, k):
    top_k = recommended[:k]

    hits = 0

    for item in top_k:
        if item in relevant:
            hits += 1

    precision = hits / k
    recall = hits / len(relevant)

    return [float(precision), float(recall)]


# Test cases
print(precision_recall_at_k(
    [1, 3, 5, 7, 9],
    [1, 2, 3, 4, 5],
    3
))

print(precision_recall_at_k(
    [10, 20, 30],
    [1, 2, 3],
    3
))

print(precision_recall_at_k(
    [10, 20, 30, 40, 50],
    [20, 40, 60, 80],
    4
))