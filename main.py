# 11
matn = input()
teskari = ""
for harf in matn:
    teskari = harf + teskari
print(teskari)

# 12
matn = input()
unli = "aeiouAEIOU"
sanoq = 0
for harf in matn:
    if harf in unli:
        sanoq += 1
print(sanoq)

# 13
matn = input()
sozlar = matn.split()
print(len(sozlar))
eng_uzun = ""
for soz in sozlar:
    if len(soz) > len(eng_uzun):
        eng_uzun = soz
print(eng_uzun)

# 14
a = int(input())
b = int(input())
c = int(input())
katta = a
if b > katta:
    katta = b
if c > katta:
    katta = c
print(katta)

# 15
a = int(input())
b = int(input())
if a > b:
    kichik = b
else:
    kichik = a
print(kichik)
