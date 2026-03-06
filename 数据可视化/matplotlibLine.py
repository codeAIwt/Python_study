from pandas import *
import numpy as np
import matplotlib.pyplot as plt

s = Series(np.random.randn(10).cumsum(), index = np.arange(0,100,10))   #Series是带标签的一维数组
s.plot()     # 使用 Pandas 的内置 plot() 方法对 s 进行绘图

plt.show()
