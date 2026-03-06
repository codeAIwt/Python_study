import matplotlib.pyplot as plt
import numpy as np

# 创建图像和子图
fig, ax = plt.subplots()
line, = ax.plot(np.random.randn(50).cumsum(), 'b-')  # 初始曲线

plt.ion()  # 开启交互模式（允许更新图形）
plt.show()

# 后续更新 subplot 中的内容（注意：不要关闭窗口）
for i in range(5):
    new_data = np.random.randn(50).cumsum()
    line.set_ydata(new_data)
    ax.relim()              # 重新计算坐标轴范围
    ax.autoscale_view()     # 自动缩放
    fig.canvas.draw()       # 重绘图像
    fig.canvas.flush_events()
