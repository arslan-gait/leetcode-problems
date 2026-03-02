# https://www.youtube.com/watch?v=3SZCi1M7F1E

def A(N):
    if N < 2: return ""

    val = {
        2: "15",
        3: "555",
        4: "1515",
    }

    first_mod = N % 3

    if first_mod == 0: return val[3] * (N // 3)
    if first_mod == 1: return f"{val[4]}{(N - 4) // 3 * val[3]}"
    if first_mod == 2: return f"{val[2]}{(N - 2) // 3 * val[3]}"


for i in range(2, 1000):
    if int(A(i)) % 3 != 0: raise(i)
