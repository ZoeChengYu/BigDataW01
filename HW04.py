import time
import random

def swich(a,b):
    sd=a
    a=b
    b=sd
    return a,b
def sort_common(A:list[int]):
    index=0
    jndex=0
    while(index<len(A)):
        for i in range(index+1,len(A),1):
            if A[i]>A[index]:
                A[i],A[index]=swich(A[i],A[index])
        index+=1
    while(jndex<len(A)):
        #print(A[jndex],end=" ")
        jndex+=1

min=1
max=999
item=10000
quesion_data=[random.randint(min,max) for _ in range(item)]
runtimes=10
print(f"開始進行 {runtimes} 次排序實驗 (資料量: {item} 筆)...")

start_time=time.time()
for _ in range(runtimes):
    data=quesion_data.copy()
    sort_common(data)
worktime_cummon=time.time()-start_time
print(f"【選擇排序法】總耗時: {worktime_cummon:.4f} 秒")

start_time=time.time()
for _ in range(runtimes):
    data=quesion_data.copy()
    data.sort(reverse=True)
worktime_sort=time.time()-start_time
print(f"【內建 sort()】 總耗時: {worktime_sort:.4f} 秒")
