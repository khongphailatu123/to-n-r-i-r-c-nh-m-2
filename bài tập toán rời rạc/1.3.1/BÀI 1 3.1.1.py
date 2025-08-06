# Thay a = True, b = False bằng:
a = 3 > 5      # False
b = 4 != 4     # False
a = False  # Vì 3 > 5 là sai
b = False  # Vì 4 != 4 là sai
# GIẢI THÍCH
a = False  # Vì 3 > 5 là sai
b = False  # Vì 4 != 4 là sai

print("a and b =", a and b)  # False and False → False
print("a or b =", a or b)    # False or False → False
print("a ^ b =", a ^ b)      # False ^ False → False (vì giống nhau)
print("not a =", not a)      # not False → True

