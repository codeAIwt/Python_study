lst = [1,2,3,4,5,6,7,8,9,10]
print(type(iter(lst))) #<class 'list_iterator'>
a = iter(lst) #将列表转化为迭代器
print(next(a)) #1
print(next(a)) #2
print(a.__next__())#3
print(a.__next__())#4

# 迭代器的实现, eg:实现一个可回滚的Range函数
class MyRange: #定义一个可迭代对象，用于新生成一个迭代器
    def __init__(self,start,end,step=1):
        self.start = start
        self.end = end
        self.step = step
    def __iter__(self): #将类转化为迭代器
        return MyRange0(self.start,self.end,self.step) #返回一个新的迭代器
    
class MyRange0:
    def __init__(self,start,end,step=1):
        self.start = start
        self.end = end
        self.step = step
    def __iter__(self): #将类转化为迭代器
        return self
    def __next__(self): #实现迭代器的next方法
        if self.start < self.end:
            self.start += self.step
            return self.start - self.step
        else:
            raise StopIteration #抛出异常，停止迭代
range1 = MyRange(1,10,step=2) #创建一个可迭代对象
print([i for i in range1])#输出可迭代对象中的元素,每次调用时都会生成一个新的迭代器，所以后一个调用仍旧与此调用结果一致,1,3,5,7,9
print([i for i in range1])#输出迭代器对象中的元素,1,3,5,7,9


range2 = MyRange0(1,10,step=2) #创建一个迭代器对象
print([i for i in range2])#输出迭代器对象中的元素,1,3,5,7,9
print([i for i in range2])#此时直接调用迭代器range2中的元素，由于上一个调用，已经为空，无法输出


#yield关键字的作用：
#yield语句的作用类似于return语句，但是yield语句不会结束函数的执行，而是将函数的状态保存下来，下次调用时从yield语句的下一行开始执行
def Zrange(n):
    print("Beginning of Zrange")
    i = 0
    while i < n:
        print("before yield  ", i)
        yield i #yield关键字，用于暂停函数的执行，将i的值返回给调用者，同时保留函数的状态，下次调用时从yield语句的下一行开始执行
        i += 1
        print("after yield ", i)
    print("ending of Zrange")
 
#初次调用不执行，仅返回迭代对象
zrange = Zrange(3)
print("1: --------------")
print(zrange.__next__())
print("2: --------------")
print(zrange.__next__())
print("3: -------------")
print(zrange.__next__())
print("4: --------------")
'''
1: --------------
Beginning of Zrange
before yield   0
0
2: --------------
after yield  1
before yield   1
1
3: -------------
after yield  2
before yield   2
2
4: --------------
'''

#八皇后问题
def conflict(state,NextX):#state：已经放置的皇后的位置，NextX：下一个皇后的位置
    NextY= len(state)
    if NextY != 0:
        for i in range(NextY):
            if abs(state[i] - NextX) in (0,NextY - i):
                return True#存在冲突，返回True
    return False
def findSolution(n:int, state:tuple)->tuple:
    for pos in range(n):
        if not conflict(state, pos):
            if len(state) == n - 1:
                yield (pos,)
            else:
                for result in findSolution(n, state + (pos,)):
                    yield (pos,)+result
result = findSolution(8,())
print([i for i in result])
print('-'*10)


#求所有排列
def change(a, b):
    a, b = b, a
def AllArrangement(seq):
    if len(seq) <= 1:
        return [seq]
    state = []

    for i in range(len(seq)):
        for item in AllArrangement(seq[:i]+seq[i+1:]):
           state.append([seq[i]]+item)
    return state
print(AllArrangement([1,2,3]))