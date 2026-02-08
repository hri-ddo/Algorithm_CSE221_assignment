def merge_sort2(arr):
    s=[]
    if len(arr)>1:
        left_arr=arr[:len(arr)//2]
        right_arr=arr[len(arr)//2:]
        left_arr=merge_sort2(left_arr)
        right_arr=merge_sort2(right_arr)
        i=j=0
        while i<len(left_arr) and j<len(right_arr):
            left_val,right_val=left_arr[i],right_arr[j]
            if isinstance(left_val,(int,float)) and isinstance(right_val,(int,float)):
                cond=left_val<right_val
            elif isinstance(left_val,str) and isinstance(right_val,str):
                cond=left_val<right_val
            else:
                cond=isinstance(left_val,(int,float))
            if cond:
                s.append(left_arr[i])
                i+=1
            else:
                s.append(right_arr[j])
                j+=1
        s.extend(left_arr[i:])
        s.extend(right_arr[j:])
        return s
    else:
        return arr
if __name__=="__main__":
    arry=['c','a',1,10,2,5,10]
    arr=merge_sort2(arry)
    print(*arr)