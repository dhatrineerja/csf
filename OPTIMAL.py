miss=0
hit=0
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
            hit+=1
            print(que)
        else:
            future_use=[]
            for j in range(fr):
                if que[j] not in ref[i+1:]:
                    future_use.append(9999)
                else:
                    future_use.append(ref[i+1:].index(que[j]))
            
            replace_index=future_use.index(max(future_use))
            que[replace_index]=ref[i]
            miss+=1
            print(que)
            
hitratio=hit/len(ref)
missratio=miss/len(ref)
print("Hit ratio : ",hitratio)
print("Miss ratio : ",missratio)