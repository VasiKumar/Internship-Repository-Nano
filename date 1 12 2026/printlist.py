def printing(list1,i=0):
    if(i==len(list1)):
        return
    
    print( list1[i])
    printing(list1,i+1) 
xyz=[1,2,3,4,5,6,7]
printing(xyz)