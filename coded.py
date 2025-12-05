import matplotlib.pyplot as plt
import numpy as np
a = int(input("Marks of Physics :"))
b = int(input("Marks of Chemistry :"))
c = int(input("Marks of Maths :"))
d = int(input("Marks of CSE :"))
e = int(input("Marks of English :"))
n = np.array([a,b,c,d,e])
denote=np.array(["Physics","Chemistry","Maths","CSE","English"])
plt.figure(1)
plt.pie(n, labels = denote, autopct = "%.1f%%", startangle = 90)

y = int(input("""Choose subject for the trend :
1) Physics
2) Chemistry
3) Maths
4) CSE
5) English --> """))
if y==1:
    a1 = int(input("1st test of physics :"))
    a2 = int(input("2nd test of physics :"))
    a3 = int(input("3rd test of physics :"))
    a4 = int(input("4th test of physics :"))
    n1 = np.array([a1,a2,a3,a4])
    y1 = np.array([1,2,3,4])
    plt.figure(2)
    plt.plot(n1, y1, linestyle = "dotted", marker="v", color = "red")
    plt.show()
elif y==2:
    q1 = int(input("1st test of chemistry :"))
    q2 = int(input("2nd test of chemistry :"))
    q3 = int(input("3rd test of chemistry :"))
    q4 = int(input("4th test of chemistry :"))
    n2 = np.array([q1,q2,q3,q4])
    y2=([1,2,3,4])
    plt.figure(2)
    plt.plot(n2, y2, linestyle = "dotted", marker = "v", color = "red")
    plt.show()
elif y==3:
    w1 = int(input("1st test of maths :"))
    w2 = int(input("2nd test of maths :"))
    w3 = int(input("3rd test of maths :"))
    w4 = int(input("4th test of maths :"))
    n3 = np.array([w1,w2,w3,w4])
    y3 = np.array([1,2,3,4])
    plt.figure(2)
    plt.plot(n3, y3, linestyle = "dotted", marker = "v", color = "red")
    plt.show()
elif y==4:
    e1 = int (input("1st test of cse :"))
    e2 = int(input("2nd test of cse :"))
    e3 = int(input("3rd test of cse :"))
    e4 = int(input("4th test of cse :"))
    n4 = np.array([e1,e2,e3,e4])
    y4 = np.array([1,2,3,4])
    plt.figure(2)
    plt.plot(n4, y4, linestyle = "dotted", marker = "v", color = "red")
    plt.show()
elif y==5:
    t1 = int(input("1st test of english :"))
    t2 = int(input("2nd test of english :"))
    t3 = int(input("3rd test of english :"))
    t4 = int(input("4th test of english :"))
    n5 = np.array([t1,t2,t3,t4])
    y5 = np.array([1,2,3,4])
    plt.figure(2)
    plt.plot(n5, y5, linestyle = "dotted", marker = "v", color = "red")
    plt.show()
else:
    print("Out of bounds choice...")
    plt.show()

