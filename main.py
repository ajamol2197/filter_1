r = [8, 11, 65, 4, 1, 20, 33, 19]
print(r)

r2 = list(filter(lambda el: el % 2 == 0, r))
print(r2)



m = ['olma', 'anjir', 'uzum', 'nok', 'ananas']
print(m)

r2 = list(filter(lambda rl: len(rl) > 3, m))
print(r2)



n = ['Abdulla', 'Tom', 'Alex', 'Ali', 'Bob ',]
print(n)

r = list(filter(lambda el: el[0] == 'A', n))
print(r)
