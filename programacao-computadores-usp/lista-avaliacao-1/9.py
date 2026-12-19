
def strings(a,b):
    iguais = 0
    for i in range(min(len(a), len(b))):
        if a[i] == b[i]:
            iguais += 1
    return len(a), len(b), iguais

print(strings('casa','bola')) # ou qualquer palavras q quiser