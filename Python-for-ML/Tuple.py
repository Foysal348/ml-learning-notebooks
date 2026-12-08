#Tuple Declaration
Tuple=(1,2,3,4,6)
print(Tuple)
print(type(Tuple))

#Indexwise print
print(Tuple[4])

#Slicing
print(Tuple[1:4:2])

#Mutability(Tuple->Immutable)
list1=[1,2,3,3,4,5,6,7,8,10]
list1.append(12)
print(list1)
list1[4]=0
print(list1)
"""Tuple[6]=13#'tuple' object does not support item assignment
print(Tuple)
# 'tuple' object does not support item assignment
Tuple.append(4)
print(Tuple)#'tuple' object has no attribute 'append'"""

#Count -> tuple.count(value)
Tuple2=(1,2.4,2,3,4.2,2,"SK",True,[1,2,3,4])#Can be Include all Data Type and also a list
print(Tuple2.count(2))

#Find of a value -> tuple.index()
Tuple_2=(101,200,300,402,306)
print(Tuple_2.index(300))#if found return index.if no ,then return ValueError: tuple.index(x): x not in tuple

#Length -> len(tuple)
Tuple3=(1,2.4,"SK",True,[1,2,3,4])
print(len(Tuple3))

#Maximum
Tuple4=(15,21,13.2,33,11,21)
print(max(Tuple4))

#Minimum
print(min(Tuple4))

#Sumation
print(sum(Tuple4))

#Sorted Tuple ->sorted(tuple)
sorted(Tuple4)

#List to Tuple -> tuple(iterable)
list1=[1,2,3,3,4,5,6,7,8,10]
Tuple5=tuple(list1)
print(Tuple5)
