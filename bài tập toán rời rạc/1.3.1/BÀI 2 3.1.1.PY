# Thử thay a ^ b bằng a and (not b) và so sánh kết quả:
a = True
b = False

print("a ^ b =", a ^ b)                  # True
print("a and (not b) =", a and (not b))  # True and True → True
# giải thích:
a = True
b = True
print("a ^ b =", a ^ b)                  # False (giống nhau)
print("a and (not b) =", a and (not b))  # True and False → False

