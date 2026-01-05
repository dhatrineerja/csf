hit=0
miss=0
ix=0
fr=int(input("enter frame size : "))
ref=input("enter string : ")
que=[]

for i in range(len(ref)):
    if len(que)<fr:
        que.append(ref[i])
        miss=miss+1
        print(que)
    else:
        if ref[i] in que:
            hit=hit+1
            print(que)
        else:
            que[ix]=ref[i]
            miss=miss+1
            print(que)
            if(ix==2):
                ix=0
            else:
                ix=ix+1
                
hitratio=hit/len(ref)
missratio=miss/len(ref)
print("Hit ratio: ",hitratio)
print("Miss ratio : ",missratio)