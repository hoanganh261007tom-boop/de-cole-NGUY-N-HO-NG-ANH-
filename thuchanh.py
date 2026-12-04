

def nguyento():
    lists = []
    for j in range(2, 1000):
        for i in range(2, int(j**0.5) + 1):
            if j % i == 0:
                break
        else:
            lists.append(j)
    return lists
ds = nguyento()
print(ds)
