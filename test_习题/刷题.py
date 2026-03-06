import os
import sys
import math
global s
# 请在此输入您的代码
a,b,c = map(int,input().split())
s = set()

#a表示确定可以的分
#b:无法得分的
#c:不确定的
#fn = a/(b*n-c)
#向下取整的fn(ceil)<fn<|fn|(abs)时的n值的数目为？

for n in range(1,100000):
    if (b*n-c) < 0:
        F = a/(b*n-c)
        if math.ceil(F) < F:
            if n*b != c:
                s.add(n)

print(len(s))
  