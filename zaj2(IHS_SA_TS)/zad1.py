def swap(s, i, j):
    s2 = s.copy()
    s2[i], s2[j] = s[j], s[i]
    return s2

def insert(s, i, j):
    s2 = s[:i] + s[i+1:j+1] + [s[i]] + s[j+1:]
    return s2

def invert(s, i, j):
    s2 = s[:i] + list(reversed(s[i:j])) + s[j:]
    return s2

s = [1, 2, 3, 4, 5, 6]
print(swap(s, 2, 3))
print(invert(s, 1, 4))
print(insert(s, 1, 3))