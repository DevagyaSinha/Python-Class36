def group_reverse(n):
    arr=[1,2,3,4,5]
    for i in (0,6,n):
        arr[i:i+n]=arr[i:i+n][::-1]
    return arr

input("group_revrse(n) reverses the particular array together in chunks of n ")
print("group_reverse(2)=",group_reverse(2))
print("group_reverse(3)=",group_reverse(3))

n=int(input("enter the number"))
print("group_reverse(n)=",group_reverse(n))