s = "MCMXCIV"
dct = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

s = list(s)
son = 0 

for i in range(len(s)):
    if i < len(s) - 1 and dct[s[i]] < dct[s[i+1]]:
        son -= dct[s[i]]
    else:
        son += dct[s[i]]
    
print(son)  