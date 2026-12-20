
# ---------------- Q1 ----------------
print("Q1:", end=" ")
i = 1
while i <= 5:
    print(i, end=" ")
    i += 1
print()

# ---------------- Q2 ----------------
print("Q2:", end=" ")
i = 1
while i <= 5:
    if i == 3:
        i += 1
        continue
    print(i, end=" ")
    i += 1
print()

# ---------------- Q3 ----------------
print("Q3:", end=" ")
i = 1
while i <= 10:
    if i == 6:
        break
    print(i, end=" ")
    i += 1
print()

# ---------------- Q4 ----------------
print("Q4:", end=" ")
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i, end=" ")
print()

# ---------------- Q5 ----------------
print("Q5:")
i = 1
while i <= 5:
    if i % 2 == 0:
        print("Even", i)
    else:
        print("Odd", i)
    i += 1

# ---------------- Q6 ----------------
print("Q6:", end=" ")
i = 1
while i <= 10:
    if i % 2 == 0:
        i += 1
        continue
    print(i, end=" ")
    i += 1
print()

# ---------------- Q7 ----------------
print("Q7:", end=" ")
i = 1
s = 0
while i <= 5:
    if i == 4:
        break
    s += i
    i += 1
print(s)

# ---------------- Q8 ----------------
print("Q8:", end=" ")
i = 1
while i <= 5:
    if i == 2:
        i += 2
        continue
    print(i, end=" ")
    i += 1
print()

# ---------------- Q9 ----------------
print("Q9:", end=" ")
i = 5
while i >= 1:
    if i == 3:
        break
    print(i, end=" ")
    i -= 1
print()

# ---------------- Q10 ----------------
print("Q10:", end=" ")
i = 0
while i < 10:
    i += 1
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()

# ---------------- Q11 ----------------
print("Q11:", end=" ")
i = 1
while i <= 5:
    print(i, end=" ")
    if i == 3:
        i += 2
    else:
        i += 1
print()

# ---------------- Q12 ----------------
print("Q12:", end=" ")
i = 1
while i <= 7:
    if i == 4:
        print("X", end=" ")
        i += 1
        continue
    print(i, end=" ")
    i += 1
print()

# ---------------- Q13 ----------------
print("Q13:", end=" ")
i = 1
count = 0
while i <= 6:
    if i % 2 == 0:
        count += 1
    i += 1
print(count)

# ---------------- Q14 ----------------
print("Q14:", end=" ")
i = 1
while i <= 10:
    if i == 5:
        i += 1
        continue
    if i == 8:
        break
    print(i, end=" ")
    i += 1
print()

# ---------------- Q15 ----------------
print("Q15:", end=" ")
i = 1
while i <= 5:
    if i < 3:
        print("A", end=" ")
    elif i == 3:
        print("B", end=" ")
    else:
        print("C", end=" ")
    i += 1
print()

# ---------------- Q16 (Tricky Increment) ----------------
print("Q16:", end=" ")
i = 1
while i <= 5:
    print(i, end=" ")
    i = i + 1
    i += 1
print()

# ---------------- Q17 (Break + Continue) ----------------
print("Q17:", end=" ")
i = 0
while i < 10:
    i += 1
    if i == 3:
        continue
    if i == 7:
        break
    print(i, end=" ")
print()

# ---------------- Q18 (Nested If) ----------------
print("Q18:", end=" ")
i = 1
while i <= 6:
    if i % 2 == 0:
        if i == 4:
            print("FOUR", end=" ")
        else:
            print("E", end=" ")
    else:
        print("O", end=" ")
    i += 1
print()

# ---------------- Q19 (Very Tricky) ----------------
print("Q19:", end=" ")
i = 1
x = 0
while i <= 6:
    if i == 3:
        i += 1
        continue
    if i == 5:
        break
    x += i
    i += 1
print(x)

