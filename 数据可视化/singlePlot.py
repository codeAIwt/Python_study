import matplotlib.pyplot as plt
import matplotlib
from numpy.random import randn


# 设置全局中文字体为 SimHei（黑体），适合 Windows
matplotlib.rcParams['font.family'] = 'SimHei'

# 防止负号 "-" 显示为乱码
matplotlib.rcParams['axes.unicode_minus'] = False

# 示例绘图
plt.plot(randn(50).cumsum())
plt.title("一张简单的图")  
plt.xlabel("横轴")
plt.ylabel("纵轴")
plt.show()


