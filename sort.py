import random
l=list()
q=list()

for i in range(0,100):                  #создание списка со случайными значениями
     c=random.randint(1,1_000)
     l.append(c)
     q.append(c)

k=0         #переменная для проверки, есть ли ещё инверсии в списке
z=0         #количество сравнений

print("исходный список: ", l,'\n')

while True:                                 #сортировка пузырьком
    k=0
    for i in range(0,len(l)-1): 
        if l[i]<l[i+1]:
            l[i], l[i+1] = l[i+1], l[i]
            print(l,'\n')
            k+=1
            z+=1
    
    if k==0:            #если инверсий нет, то список отсортирован
        break
print('^отсортированный список^','\n')

print("исходный список: ", q,'\n')           

i=0                         #итератор
s=0                         #количество сравнений
for i in range(0,len(q)):               #сортировка выбором
    mx=q[i]
    for j in range(i,len(q)):
        if mx<q[j]:
            s+=1
            mx=q[j]
            mxi=j
    
    q[i], q[mxi] = mx, q[i]
    print(q,'\n')

print('^отсортированный список^','\n')

print (f'количество сравнений в сортировке пузырьком: {z}, а в сортировке выбором: {s}')
    
    




