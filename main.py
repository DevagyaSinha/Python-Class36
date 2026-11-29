def reverse(n):
    arr,i,j=list(range(1,n+1)),0,n-1
    if i<j:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1;j-=1
    return arr

input('reverse(n) builds[1...n] flip elements with 2 pointers')
print("reverse(4)=",reverse(4))
print("reverse(5)=",reverse(5))

n=int(input("enter the number"))
print("reverse(n)=",reverse(n))