
file = 'C:\\Users\\Administrator\\Desktop\\1.txt'

#buffering 0 无缓冲 1 行缓冲 -1 全缓冲
#encoding 编码格式
#errors 错误处理
#newline 换行符
#closefd 是否关闭文件描述符
#opener 打开文件的函数
#f = open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

f1 = open(r'C:\\Users\\Administrator\\Desktop\\1.txt',"w")#w:写入模式，会覆盖原文件内容
f1.close()


f1 = open(rb'C:\\Users\\Administrator\\Desktop\\1.txt')#二进制文件
#open() 打开文件，返回文件对象
f1.close()
#关闭文件，释放文件对象的资源

f = open(r'C:\\Users\\Administrator\\Desktop\\1.txt')
data = f.read()
#read() 读取文件内容，返回字符串,默认读取所有内容，可以指定读取的字符数
#光标会移动到文件末尾，再次读取时，不会读取到任何内容
#不带参数的read方法（选项d）会一次性读取整个文件内容到内存中，这对于大文件来说显然会占用大量内存，可能导致内存不足，效率低下。
#如果文件非常大，建议使用readline()方法逐行读取文件内容，或者使用for循环逐行读取文件内容。

data1 = f.readline()
#readline() 读取文件的一行内容，返回字符串,光标会移动到下一行
#会读取换行符，
#如果文件中没有换行符，会读取到整个文件的内容

data2 = f.readlines()
#readlines() 读取文件的所有行,返回列表，光标会移动到文件末尾
data3 = f.readlines()[1::2]
#读取文件的所有行，返回列表，光标会移动到文件末尾，从第1行开始，每隔2行读取一次，返回列表，光标会移动到文件末尾


#-----------------------------------------------------------------

count = f.write('hello')
#write() 文件尾部写入文件内容，返回写入的字符数
f.writelines(['hello\n','world\n'])
#与readlines() 相反，readlines() 读取文件的所有行，返回列表
#writelines() 写入文件的所有行，返回写入的字符数


word = data.split()#默认以空格为分隔符，返回列表，可以指定分隔符

#随机访问文件
#seek(offset, whence)方法用于将文件指针移动到指定的位置。
f.seek(5)#光标移动到第5个字符
f.seek(0)           # 回到文件的起始位置
f.seek(0, 2)        # 回到文件的末尾
f.seek(0, 1)        # 回到文件的当前位置
f.seek(-3, 2)       # 回到文件的倒数第三个字符

f.tell()            # 获取文件光标的现有位置


with open('log1') as obj1, open('log2') as obj2:
    pass 
#with语句会自动关闭文件，即使在文件处理过程中发生异常也会自动关闭文件

import time
from datetime import datetime

file_path = r'c:\python\source.txt'

with open(file_path, 'r') as f:
    line_count = 0
    for line in f:
        line = line.rstrip('\n')
        times = datetime.now().strftime('[%Y-%m-%d %H:%M:%S]')
        
        print(f"{times} {line}")
        line_count += 1
        # 每行间隔1秒
        time.sleep(1)
        # 每5行后暂停
        if line_count % 5 == 0:
            input("按回车键继续")

