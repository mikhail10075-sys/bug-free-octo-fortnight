test_dict = {'a' : 12, 'b' : 2, 'c': 8, 'd' :-2,'e':2, 'f':2, 'g' : 13, 'h' : '91', 'j' :103}
print(test_dict)

K = 2
res = 0

for i in test_dict.values():
    if i == K:
        res += 1

print(res)