import matplotlib.pyplot as plt
import time

# 保存原始设置
original_font_settings = {
    'font.family': plt.rcParams['font.family'],
    'font.weight': plt.rcParams['font.weight'],
    'font.size': plt.rcParams['font.size']
}

# 应用新字体设置
font_options = {
    'family': 'monospace',
    'weight': 'bold',
    'size': 14
}
plt.rc('font', **font_options)

# 示例数据和绘图
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("New Configurations for Fonts")
plt.pause(3)  # 暂停并显示3秒，不阻塞整个程序

# 恢复原来的字体设置
plt.rcParams.update(original_font_settings)

# 显式创建新图形窗口
fig = plt.figure()

# 再绘一个图，验证是否恢复
plt.plot([1, 2, 3], [3, 2, 1])
plt.title("Restored Font Settings")
plt.show()

# 恢复原始字体设置
plt.rc('font', **original_font)
