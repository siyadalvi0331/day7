#sort dictionary by key and value
# d={
#     "c":3,
#     "b":2,
#     "a":1
# }
# print(dict(sorted(d.items())))
# print(dict(sorted(d.items(),key=lambda x:x[1],reverse=True)))


#remove all element from dictionary
# d={
#     "c":3,
#     "b":2,
#     "a":1
# }
# d.clear()
# print(d)

#count the no of non empty values
# my_dict={"a":1,"b":"","c":3,"d":None,"e":"five"}
# count=sum(1 for v in my_dict.values() if v)
# print(count)


######################## Queue ###################################

#queue without size
# import sys
# class Queue:
#     def __init__(self, queuesize=None):
#         self.queuelist = []  
#     def enqueue(self, value):
#         self.queuelist.append(value)
#     def dequeue(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         else:
#             return self.queuelist.pop(0)  # remove first element
#     def displayqueue(self):
#         print(self.queuelist)
#     def isEmpty(self):
#         return self.queuelist == []
#     def deletequeue(self):
#         self.queuelist = None
#         return "Queue is deleted"
#     def peek(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         else:
#             return self.queuelist[0]
# queueobj = Queue()
# while True:
#     print("\n1. Enqueue element in queue")
#     print("2. Display queue elements")
#     print("3. Check if queue is empty")
#     print("4. Dequeue element from queue")
#     print("5. Delete queue")
#     print("6. Peek operation")
#     print("7. Exit")

#     choice = int(input("Enter your choice: "))
#     if choice == 1:
#         val = int(input("Enter the value to enqueue: "))
#         queueobj.enqueue(val)
#     elif choice == 2:
#         queueobj.displayqueue()
#     elif choice == 3:
#         print(queueobj.isEmpty())
#     elif choice == 4:
#         print(queueobj.dequeue())
#     elif choice == 5:
#         print(queueobj.deletequeue())
#     elif choice == 6:
#         print(queueobj.peek())
#     elif choice == 7:
#         sys.exit()
#     else:
#         print("Invalid choice! Try again.")


#queue with size

# import sys
# class Queue:
#     def __init__(self, queuesize):  
#         self.queuelist = []        
#         self.queuesize = queuesize
#     def isfull(self):
#         return len(self.queuelist) == self.queuesize

#     def enqueue(self, value):
#         if self.isfull():
#             print("Queue is full")
#         else:
#             self.queuelist.append(value)

#     def displayqueue(self):
#         print(self.queuelist)
#     def isEmpty(self):
#         return self.queuelist == []


#     def dequeue(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         else:
#             return self.queuelist.pop(0)  

#     def deletequeue(self):
#         self.queuelist = None
#         return "Queue is deleted"
#     def peek(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         else:
#             return self.queuelist[0]

# size = int(input("Enter the size of queue: "))
# queueobj = Queue(size)

# while True:
#     print("\n1. Enqueue element in queue")
#     print("2. Display queue elements")
#     print("3. Check if queue is empty")
#     print("4. Dequeue element from queue")
#     print("5. Delete queue")
#     print("6. Peek operation")
#     print("7. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         val = int(input("Enter the value for queue: "))
#         queueobj.enqueue(val)
#     elif choice == 2:
#         queueobj.displayqueue()
#     elif choice == 3:
#         print(queueobj.isEmpty())
#     elif choice == 4:
#         print(queueobj.dequeue())
#     elif choice == 5:
#         print(queueobj.deletequeue())
#     elif choice == 6:
#         print(queueobj.peek())
#     elif choice == 7:
#         sys.exit()
#     else:
#         print("Invalid choice! Try again.")

######################### time complexity ####################################
#constant time complexity=o(1)
# o(1)=constant Time
# array=[1,2,3,4,5]
# array[0]

# array=[2,3,4,5,6]
# array[0]==>o(1)constant time
# array[1]==>o(1)constant time
# array[2]==>o(1)constant time
# array[3]==>o(1)constant time
# array[4]==>o(1)constant time

#linear time complexity=o(n)

# array=[1,2,3,4,5]
# for element in array:
#     print(element)
    #linear time since it is visiting every element of array


#logarithmic time complexity=o(logn)

# array=[1,2,3,4,5]
# for index in range(0,len(array),3):
#     print(array[index])
    #logaithmic time since it is visiting only some elements


#quatradic time complexity=o(n^2)

# array=[1,2,3,4,5]
# for x in array:
#     for y in array:
#         print(x,y)
#looking ar a every index in the array twice

#exponencial=o(2^n)
# def fibonacci(n):
#     if n<=1:
#         return n
#     return fibonacci(n-1)+fibonacci(n-2) 
# double recursion in fibonacci


#                      time complexity          space complexity
# create stack           o(1)                      o(1)
# push                   o(1)/o(n^2)               o(1)
# pop                    o(1)                      o(1)
# peek                   o(1)                      o(1)
# isempty                o(1)                      o(1)
# delete entire stack    o(1)                      o(1) 


# stack using list
# -easy to implement
# -speed problem when it grown

# stack using linked list
# -fast performance
# -implementation is not easy


#                    time complexity          space complexity
# create queue           o(1)                      o(1)
# enqueue                o(n)                      o(1)
# dequeue                o(n)                      o(1)
# peek                   o(1)                      o(1)
# isempty                o(1)                      o(1)
# delete entire queue    o(1)                      o(1) 


# def findbiggestno(array):
#     firstvalue=array[0]===============>o(1)
#     for i in range(1,len(array)):===============>o(n)
#         if array[i]>firstvalue:==============>o(1)
#             firstvalue=array[i]==============>o(1)
#     return firstvalue        
# array=[2,4,5,6,7,1,9,3,4,5,6]
# print(findbiggestno(array))===================>o(1)


# s=input("enter string:")
# special=['@','#,"|',""]
# count=0
# for ch in s:
#     if ch in special:
#         count+=1
# print("output:",count)        


# import math
# n=int(input())
# arr=list(map(int,input().split()))
# count=0
# for num in arr:
#     root=int(math.sqrt(num))
#     if root*root==num:
#         count+=1
# print(count)        



# def linearsearch(array,target):=======>
#     for i in range(len(array)):======>o(n)
#         if array[i]==target:=======>o(1)
#             return i=======>o(1)
#     return -1    =======>o(1)
# array=[1,2,3,4,5,6,7,8,9]
# target=55======>4 we have to search
# result=linearsearch(array,target)
# if result == -1:
#     print("not found")
# else:
#     print("element found at index no",result)    




# def binarysearch(array, target):
#     start = 0
#     end = len(array) - 1
#     while start <= end:
#         mid = (start + end) // 2   
#         if array[mid] == target:
#             return mid
#         elif array[mid] < target:
#             start = mid + 1
#         else:
#             end = mid - 1
#     return -1  
# sortedarray = [1,2,3,4,5,6,7,8,9]
# target = 5
# result = binarysearch(sortedarray, target)
# if result == -1:
#     print("not found")
# else:
#     print("element found at index no", result)




# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# class LinkedList:
#     def __init__(self):
#         self.head=None
# linkedlist=LinkedList()
# linkedlist.head=Node(5)
# second     =Node(10)
# third      =Node(15)
# fourth     =Node(20)
# linkedlist.head.next=second
# second.next=third
# third.next=fourth
# print(linkedlist.head.data)
# print(second.data)
# print(third.data)
# print(fourth.data)

# while linkedlist.head!=None:
#     print("|",linkedlist.head.data,"|",linkedlist.head.next,"->",end=" ")
#     linkedlist.head=linkedlist.head.next
















    