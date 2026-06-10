matn = input().lower()
sanoq = 0

for harf in matn:
    if harf in "aeiou":
        sanoq += 1

print(sanoq)
