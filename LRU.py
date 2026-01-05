miss = 0
hit = 0
fr = int(input("Enter frame size : "))
ref = input("Enter string : ")

que = []   
page = []  
for r in ref:
    if r in que:
        hit += 1
        temp = []
        for x in page:
            if x != r:
                temp.append(x)
        temp.append(r)
        page = temp
    else:
        miss += 1
        if len(que) < fr:
            que.append(r)
        else:
            lru = page[0]
            lx = que.index(lru)
            que[lx] = r
            temp = []
            for j in range(1, len(page)):
                temp.append(page[j])
            page = temp
        page.append(r)
    print(que)

hitratio = hit / len(ref)
missratio = miss / len(ref)
print("Hit ratio :", hitratio)
print("Miss ratio :", missratio)
