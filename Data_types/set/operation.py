#Set operations

#1.Union
#2.Intersection
#3.Difference

st={1,2,3,4,5,6,7,8,9,10}
st2={5,6,7,8,9,10,11,12,13,14,15}

#Union

# 2 set combin with no duplicate
#{1,2,3,4,5,6,7,......15}

# st3=st.union(st2)
# print(st3)

#Intersection
#2 set only common elements collect

#{5,6,7,8,9,10}

# st3=st.intersection(st2)
# print(st3)

#Difference

#A-B = elements A but no elements in B
#B-A = lements B but no elements in A

#st-st2 ={1,2,3,4}
#st2=st ={11,12,13,14,15}

st3=st.difference(st2)
print(st3)