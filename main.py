import os, bisect
d = os.environ['MAKEFUN_INPUT_DIR']
f, = os.listdir(d)
a = list(map(int, open(d + '/' + f).read().split()))[1:]
w = open(os.environ['MAKEFUN_OUTPUT_DIR'] + '/' + f[:-2] + 'out', 'w')
while a:
  t = []
  for x in a[1:a[0] + 1]:
    i = bisect.bisect_left(t, x)
    t[i:i + 1] = [x]
  print(len(t), file = w)
  a = a[a[0] + 1:]
