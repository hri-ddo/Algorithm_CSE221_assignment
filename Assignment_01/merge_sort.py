def merge_sort(arr,key=lambda x:x,reverse=False):
    s=[]
    if len(arr)>1:
        left=arr[:len(arr)//2]
        right=arr[len(arr)//2:]
        left=merge_sort(left,key,reverse)
        right=merge_sort(right,key,reverse)
        i=j=0
        while i<len(left) and j<len(right):
            left_val,right_val=left[i],right[j]
            if isinstance(left_val,(int,float)) and isinstance(right_val,(int,float)):
                cond=left_val<right_val
            elif isinstance(left_val,str) and isinstance(right_val,str):
                cond=left_val<right_val
            else:
                cond=isinstance(left_val,(int,float))
            if reverse:
                cond=not cond
            if cond:
                s.append(left_val)
                i+=1
            else:
                s.append(right_val)
                j+=1
        s.extend(left[i:])
        s.extend(right[j:])
        return s
    else:
        return arr
if __name__=='__main__':
    arr=[3,'cab',2,'abc','a',1]
    l=merge_sort(arr)
    print(l)
            