class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

from re import template
# class ListNode:
from numpy import stack

global e
global i 
global j 

from numpy.core.defchararray import count
#     def __init__(self, x):, endswith
#         self.val = x
#         self.next = None
#
# 代码中的类名、方法名、参数名已经指定，请勿修改，直接返回方法规定的值即可
#
# 
# @param head ListNode类 
# @param m int整型 
# @param n int整型 
# @return ListNode类
#
class Solution:
    def reverseBetween(self , head: ListNode, m: int, n: int) -> ListNode:
        # write code here
        if not head or head.next:return head
        count = 1
        temp = head
        i = None
        j = None
        e = None
        while temp:
            if count == m-1:
                e = temp
            if count == m:
                i = temp
            if count == n:
                j = temp.next
                temp.next = None
                break
            count+=1
        stack = []
        while i:
            stack.append(i)
            i = i.next
        while e:
            e.next = stack.pop()
            e = e.next
        e.next = j
        return head

    