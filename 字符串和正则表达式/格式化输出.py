print(r'c:\program files\nokia\apps''\\')
print('c:\\program files\\nokia\\apps\\')

#格式化输出
s = (85-72)/72. * 100
print("%.1f%%" % s)
print("{:.1f}%".format(s))
print(f"{s:.1f}%")

#字符串的对齐操作
s='hello'
print(s.ljust(10,'*'))#左对齐
print(s.rjust(10,'*'))#右对齐
print(s.center(10,'*'))#居中对齐
