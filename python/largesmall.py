mark = [60, 90, 67, 20]
high = mark[0]
low = mark[0]

for m in mark:
    if m > high:
        high = m
    if m < low:
        low = m
print("largest", high)
print("smallest", low)

