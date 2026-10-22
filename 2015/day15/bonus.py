# def codes(n):
#     if n <= 1:
#         return ["0", "1"]
#     lst = []
#     for d in "01":
#         for c in codes(n - 1):
#             lst.append(d + c)
#     return lst


# print(codes(2))


def codes(n, letters):
    if n <= 1:
        return list(letters)
    lst = []
    for c in letters:
        for d in codes(n - 1, letters):
            lst.append(c + d)
    return lst


print(len(codes(3, "abc")))
