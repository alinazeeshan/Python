# p=int(input("enter the principle"))
# r=int(input("enter the rate"))
# t=int(input("enter time"))
# si=(p*r*t)/100
# print("simple intrest is equal to",si)



# p=int(input("enter the initial principal balance"))
# r=int(input("enter interest rate"))
# n=int(input("enter no. of time intrest applied"))
# t=int(input("enter time"))
# A=p*(1+r/n)**n*t
# print("amoune is equal to",A)
# ci=A-p
# print("compound intrest is eqal to",ci)

# a=int(input("enter the no"))
# b=int(input("enter the no"))
# c=a
# a=b
# b=c
# print("the swaped value",a,b)



# w=int(input("enter weight in kg"))
# h=float(input("enter height in square meter"))
# bmi=w/h
# print("bmi of person",bmi)



# p=int(input("enter principal loan"))
# r=int(input("enterrate"))
# n=int(input("entertenure in months"))
# emi=(p*r/100*(1+r/100)**n)/(1+r/100)**n-1
# print("emi is eqal to",emi)



# cities=('new york','canada','chicago')
# for city in cities:
#     print(city)



# w=(range(51))
# c=0
# for i in w:
#     if i%3==0:
#      c=c+i
# print("sum is equal to ",c)
# print("avg is equal to",c/2)



# n=int(input())
# for i in range(n+1):
#     print(n-i)



# for i in range(7,101,7):
#      print (i,end="  ")



# for i in range(1,10):
#    str="*"*i
#    print(str)


# for i in range(10,0,-1):
#     str="*"*i
#     print(str)



# n=5
# for i in range(n,0,-1):
#     print((n-i) * ' '+2*i* '*')
    


# number=[1,3,5,7,4,6,8]
# for i in number:
#     if i%2==0:
#         break
#     else:
#         print(i)

# number=[1,2,4,3,5,6,7]
# for i in number:
#     if i>=5:
#       continue
#     else:
#        print(i)
   

# number=[1,2,3,4,5,6,7,8,9]
# for i in number:
#     if i>=5:
#         break
#     else:
#         print(i) 

# avg=0
# i=0
# s=0
# c=0
# while avg<50:
#     for i in range (100):
#         s+=i
#         c+=1
#         avg=s/c
# print(avg)


# ................imp.ques

# num=int(input("enter number"))
# rev=0
# while num>0:
#     rev=(rev*10)+(num%10);
#     num=num//10
#     print(rev)



# for i in range(1,11,):
#  for j in range(1,11):
#   print(f'{i} * {j} = {i*j}')



# def add_():
#     x,y=int(input()),int(input())
#     s=x+y

#     print(s)
# add_()



# i=(input())
# cs=0
# while i!='q':
#     n=int(input())
#     cs+=n
#     print(cs)


# def csum():
#     cs=0
#     while cs!='q':
#         n=int(input("enter no."))
#         cs+=n
#         print("cum sum till now",cs)
# csum()


# def csum():
#     cs=0
#     while cs!='q':
#         n=int(input("enter no."))
#         cs+=n
#         print("cum sum till now",cs)
#     return cs
# csum()


# def mesg():
#     message="hello\n"
#     m=message*3
#     print(m)
#     return m
# mesg()



# def day():
#     day=input("enter day")
#     if day=="monday":
#         print("1")
#     elif day=="tuesday":
#         print("2")  
#     elif day=="wed":
#         print("3")
#     elif day=="thu":
#         print("4")
#     elif day=="fri":
#         print("5")
#     elif day=="sat":
#         print("6")
#     elif day=="sun":
#         print("7")
#     else:
#         print("none")
#     return day
# day()



# def sum_(a=5,b=6):
#     addition=a+b
#     print(addition)
#     return addition
# sum_()



# def mul(**var):
#     print(var)
#     a=var[5]
#     b=var[3]
#     multiplication=a*b
#     print(multiplication)
#     return multiplication
# mul()




# def sq(a=5):
#     square=a*a
#     print(square)
#     return square
# sq()

# def sq():
#     square=lambda x,y : x*y
#     square(4,6)
#     print(square)
# sq()



# f= open(r'C:\Users\Subiya Zeeshan\Desktop\python\Alina\alina.txt','r')
# print(f.read())



# class fish:
#     height=43
#     weight=65
#     age=6
#     color='red'
# zen=fish()
# print(f'weight->{zen.weight} color->{zen.color}')




# class fish:
#     def _init_():
#         height=43
#         weight=65
#         age=6
#         color='red'
#         print(age)
# #     _init_()




# class fish:
#     def __init__(self):
#        self.height=43
#        self.weight=65
#        self.age=6
#        self.color='red'
#     # method
#     def aging(self,age_inc):
#         older=self.age+age_inc
#         return older
# zen=fish()
# print(zen.aging(5))



# class fish:
#     def __init__(self,h,w,a,c):
#        self.height=h
#        self.weight=w
#        self.age=a
#        self.color=c
## method
#     def aging(self,age_inc):
#         older=self.age+age_inc
#         return older
# zen=fish(20, 2, 1, 'green')
# print(zen.aging(5))



# class employee:
#     def __init__(self,f_name,l_name):
#         self.fname=f_name
#         self.lname=l_name

#     def mail_id(self):
#         return f"{self.fname},{self.lname}@ibm.com"
    
# b=employee('zen','kete')
# b.mail_id()
# print(b.mail_id())




# class employee:
#     def __init__(self,f_name,l_name):
#         self.fname=f_name
#         self.lname=l_name
#     def cheer_msg(self):
#         return f"happy {self.lname} years {self.fname} in ibm!"
# b=employee('zen','nine')
# b.cheer_msg()
# print(b.cheer_msg())




# class A:
#      def add(self,x,y):
#         return x+y
# class B(A):
#      def sub(self,x,y):
#         return x-y
# class C():
#      def mul(self,x,y):
#         return x*y
# class D(B,C):
#      def div(self,x,y):
#         return x//y
# z=D()
# print(z.add(34,7))
# print(z.sub(56,8))
# print(z.mul(68,56))
# print(z.div(45,5))



# class A:
#     def __init__(self,x,y):
#           self.x=x
#           self.y=y
#     def area(self,x,y):
#         return x*y
# class B(A):
#     def __init__(self,x,y,z) :    
#         super().__init__(x,y)
#         self.z=z
#     def volume(self,x,y,z):
#         return self.x*self.y*self.z
# a=B(5,8,3)
# print(a.area(5,7),a.volume(3,5,7))




# str1='hello'
# str2='world'
# print(str1+str2)




# str1='hello'
# str2=4
# print(str1*str2)



# calculas=input()
# eng=input()
# eco=input()
# print(f"your marks in calculas are->{calculas}.dtype->{type(calculas)}")
# print(f"your marks in eng are->{eng}.dtype->{type(eng)}")
# print(f"your marks in eco are->{eco}.dtype->{type(eco)}")
# print()
# total=int(calculas)+int(eng)+int(eco)
# print(f"your total marks are->{total}.dtype->{type(total)}")




# name='alina zeeshan'
# for i in range(0,7):
#     print(name[i]) 




# name='alina zeeshan is so smart'
# for i in range(0,len(name)):
#     print(name[i]) 




# string='Alina Zeeshan is so smart'
# print(string.upper())
# print(string.lower())
# print(string.title())




# string='Alina Zeeshan is so smart'
# if print(string.isupper()) is 'true':
#     print()
# else:
#     print(string.upper())





# list=['cat','dog','rat','cow']
# for i in list:
#  if print((i).isupper()) is'true':
#   print()
#  else:
#   print(i.upper())


# pan='efGfsFtyggh'
# for i in range(0,6):
#  print(pan[i])
#  if print(pan[i].isupper()) is'true':
#       print("it is valid")
#  else:
#       print("it is invalid")


# pan='efGfsFtyggh'
# if len(pan)==10:
#     print(pan)
#     if print(pan.isupper()) is'true':
#       print("it is valid")
#     else:
#       print("it is invalid")




# pancard=input('enter pancard')
# if(len(pancard)==10)and(pancard[2].islower()):
#     print("it is valid")
# else:
#     print("it is not valid")    



# string='767uytfhjy98'
# print(string.isalnum())



# l='cagdfdf'
# for i in l[2:4]:
#     print(i)





# l='cagdfdffgvvvdvffd'
# for i in l[1:-1:2]:
#     print(i)




# l='cagdfdffgvvvdvffd'
# for i in l[::-1]:
#     print(i)




# l='cagdfdffgvvvdvffd'
# for i in l[-1:-8:-1]:
#     print(i)




# list=['cat','dog','rat','cow']
# for i in list[0:4:2]:
#     print(i)



# string=['cat','dog','rat','cow']
# string[0]='hen'
# print(string)



# string='gbhgdfgfbhbhj'
# print(min(string))
# print(max(string))
# print(sorted(string))



# l=['cat','dog','rat','cow']
# print("\n".join(l))




# r='bhghgjjhdhgfnhhf'
# print(r.split("&"))



# r='bhghgjjhdhgfnhhf'
# print(r.split("g"))



# string='gvggbjjbfbmbggdsxgjh'
# print(string.startswith('f'))




# string='gvggbjjbfbmbggdsxgjh'
# print(string.endswith('h'))



# string='gv ggbjj bfbmb ggdsxgjh'
# print(string.isalpha())



# string="     tyh gg hg ghd dg hvhf hg     "
# print(string.strip())
# print(string.rstrip())
# print(string.lstrip())



# pet=['cat','dog','rat','cow']
# new_pet=['d','t','u']
# for i in new_pet:
#  pet.append(i)
#  print(pet)


# l=['mon','tue','wed','thu','fri']
# l[0],l[2]=l[2],l[0]
# print(l)




# l=['mon','tue','wed','thu','fri']
# k=l
# k[0]='sun'
# print(k)



# l=['mon','tue','wed','thu','fri']
# add=['sun','sat',10,78.9,False]
# for i in add:
#     l.append(i)
# print(l)



# l=['mon','tue','wed','thu','fri']
# add=['sun','sat',10,78.9,False]
# l.insert['l','add']
# print(l)


# l=['mon','tue','wed','thu','fri']
# del l[2]
# print(l)




# l=['mon','tue','wed','thu','fri']
# l.pop(3)
# print(l)




# l=['mon','tue','wed','thu','fri','sat','sun']
# del l[1::2]
# print(l)



# l=['mon','tue','wed','thu','fri','sat','sun']
# l.sort()
# print(l)



# l=['mon','tue','wed','thu','fri','sat','sun']
# l.sort(reverse=True)
# print(l)



# el=[]
# for i in range(101):
#  el.append(i)
# print(el)



# lc=[i for i in range(101)]
# print(lc)




# h={1,5,2,3,7,5,2,1,4}
# print(h)



# l={'mon','tue','wed','thu','fri','sat','sun',}
# a={'mon','tue','wed','thu','fri','sat','sun'}
# for i in a:
#  l.add(i)
#  print(l)



# d={}
# for i in range(1,51):
#  t=(i,)
#  d[t]=str(i)
# print(d)



# d={}
# for i in range(1,51):
#  i=(i,)
#  d[i]=str(i)
# print(d)



# d={}
# for i in range(1,51):
#  l=(i,)
#  d[i]=str(i)
# print(d)




# mbl_team=dict([
#                ('coloradu','rockies'),
#                ('boston','red sox'),
#                ('minnesota','twins'),
#                ('milwaukee','brewers'),
#              ])
# print(mbl_team)





# mbl_team=dict(
#             coloradu='rockies',
#             boston='red sox',
#             minnesota='twins',
#             milwaukee='brewers',
#               )
# print(mbl_team)




# datesheet=dict(
#             maths='6 06 2021',
#             eng='7 06 2021',
#             sci='8 06 2021',
#             hindi='9 06 2021',
#             )
# datesheet['eng']='10 06 2021'
# datesheet['c++']='11 06 2021'
# datesheet['java']='none'
# print(datesheet)






# d={'a':10,'b':20,'c':30,'d':40}
# d.pop('a')
# print(d)


# d1={'a':10,'b':20,'c':30,'d':40}
# d2={'b':34,'d':67}
# d1.update(d2)
# d1.update([('b',200),('d',400)])
# d1.update(b=200,d=400)
# print(d1)




# l_main=[4,5,2,True,'march',7.3]
# for i in l_main[::-1]:
#     print(i)



# l_main=[4,5,2,True,'march',7.3]
# l_main.reverse()
# print(l_main)


# l_main=[4,5,2,True,'march',7.3]
# l_rev=l_main[::-1]
# l_main.extend(l_rev)
# print(l_main)



# l_main=[4,5,2,True,'march',7.3]
# for i in l_main:
#     x=str(i)
#     l_main.append(x)
# print(l_main)



# tup=([1,2,3],[4,5,6])
# for i in range(len(tup)):
#     if i==0:
#         tup[i][2]=5
#     print(tup)
    



# test_str="(7,8,9)"
# for i in test_str:
#   i=(test_str,)
# print(type(i))   



# test_str="(7,8,9)"
# for e in test_str:
#     x=int(e)
#     test_str.append(x)
# tuple(test_str)
# print(x)




# # ///by using recursion.........

# def fib_series(n):
#     if n==1:
#            print(n)
#     else:
#         s=fib_series(n-1)+fib_series(n-2) 
#         print(fib_series())




# l_str="1221"
# l_rev=l_str[::-1]
# if l_str==l_rev:
#     print('it is palindrome')
# else:
#     print('it is not palindrome')




# l=['mon','tues','wed']
# l=dict()
# print(l)


# d={0:'mon',1:'tues',2:'wed'}
# custom_sort=lambda x:x[1]
# y=sorted(d.items(),key=custom_sort)
# print(y)



 
# l=[]
# for i in range(5):
#     if i%2==0:
#         l.append(0)
#     else:
#         l.append(1)

# m=[]
# for i in range(3):
#     m.append(0)
#     m.append(1)
# print(m)    




# a=[]
# for i in range(10):
#    a.append(0)
# print(a)







