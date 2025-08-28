from collections import defaultdict

d = defaultdict(lambda : 0)
d['correct'] = 100
print(d['correct'])
print(d['wrong'])