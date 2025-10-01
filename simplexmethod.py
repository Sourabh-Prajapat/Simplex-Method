from math import *

def alter(l1, l2):
    x1=l1[0]
    i=1
    while x1==0:
        x1=l1[i]
        i+=1
    for i in range(len(l1)):
        l1[i]/=x1
    if x1==0:
        x1=1
    x2=l2[0]
    i=1
    while x2==0:
        x2=l2[i]
        i+=1
    for i in range(len(l2)):
        l2[i]/=x2
    if x2==0:
        x2=1
    if l1==l2:
        return True

def maximize(): 
    print("\nSimplex Method\n")
    n = int(input("Enter number of Basic variables: "))
    m = int(input("Enter number of Constraint equations: "))
    bv=[]

    # For Objective Function
    print("\nFor Objective function:-")
    for i in range(n):
        print("Coefficient of x",i+1,': ',sep='',end='')
        c=int(input())
        bv.append(c)
    print("Maximize Z =",end=' ')
    for i in range(n):
        print(bv[i],'x',i+1,sep="", end=" ")
        if i!=n-1:
            print('+',end=" ")
    obalter = []

    # For Constraint Equations
    constraint = []
    rhs=[]
    inequality=[]
    ineq = ["<=",">=","="]
    print("\n")
    for i in range(m):
        print("Enter coefficients for",i+1,"equation: ")
        b=[]
        for j in range(n):
            print("Coefficient of x",j+1,': ',sep='',end='')
            c=int(input())
            b.append(c)
        r=int(input("Enter RHS: "))
        rhs.append(r)
        print("Inequality::  1: <=, 2: >=, 3: =")
        while True:
            inq=int(input("Enter 1/2/3: "))
            if inq>3 or inq<1:
                print("You entered wrong inequality.")
                print("Enter it again.\n")
            else:
                break
        inequality.append(inq)
        constraint.append(b)
        print("Equation:  ",end="")
        for i in range(n):
            print(b[i],"x",i+1,sep="",end="")
            if i!=n-1:
                print(" +",end=" ")
        print(" ",ineq[inq-1],r)
        print("\n")

    # Converting inequality
    for i in range(m):
        if rhs[i]<0:
            if inequality[i]==1:
                inequality[i]=2
            elif inequality[i]==2:
                inequality[i]=1
            elif inequality[i]==3:
                print("This equation can be solved by Big M Method.\n")
                return
            for j in range(n):
                constraint[i][j]=-constraint[i][j]
            rhs[i]=-rhs[i]
        elif inequality[i]==2:
            print("This equation can be solved by Big M Method.\n")
            return
        elif inequality[i]==3:
            print("This equation can be solved by Big M Method.\n")
            return
        
    # Checking alternative optima
    alop=0
    for i in constraint:
        if(alter(list(bv),list(i))):
            alop=1
            break

    # Adding slack variables
    for i in range(m):
        for j in range(i):
            constraint[j].append(0)
        constraint[i].append(1)
        for j in range(i+1,m):
            constraint[j].append(0)
        bv.append(0)
    
    # Printing Objective Function
    print("Objective Function:- ")
    print("                  Maximize Z =",end=' ')
    for i in range(n):
        print(bv[i],'x',i+1,sep="", end=" ")
        print('+',end=" ")
    t=m+1
    for i in range(m):
        print(bv[n+i],'x',t,sep="",end=" ")
        if i!=m-1:
            print('+',end=" ")
        t+=1

    # Printing Constraint Equations
    t=m+1
    print("\nSubjected to: ")
    for i in range(m):
        print("                  ",end="")
        for j in range(n):
            print(constraint[i][j],"x",j+1,sep="",end="")
            print(" +",end=" ")
        print(1,"x",t," = ",rhs[i],sep="")
        t+=1

    s=""
    s1=""
    for i in range(n+m+1):
        s+="-------"
        s1+="======="

    # Cb
    basicvb = []
    for i in range(m):
        basicvb.append(n+i)

    print("\n\n",s1,sep="")
    for i in range(m):
        print("x",basicvb[i]+1,"    |  ",sep="",end=" ")
        for j in range(n+m):
            print(float(constraint[i][j]),end="  ")
        print(round(rhs[i],2))

    # Calculation
    cz = []
    ind=-1
    val=0
    for i in range(n+m):
        y=0
        for j in range(m):
            y=y+bv[basicvb[j]]*constraint[j][i]
        x=bv[i]-y
        if x>0 and x>val:
            ind=i
            val=x            
        cz.append(x)
    y=0
    for i in range(m):
        y=y+bv[basicvb[i]]*rhs[i]
    cz.append(y)
    print(s)
    print("cj-zj | ",end="  ")
    for i in cz:
        print(float(i),end="  ")
    
    while ind!=-1:
        print("\n",s1,sep="")
        r=-1
        min1 = float('inf')
        p=0
        u=0
        for i in range(m):
            if constraint[i][ind]<=0:
                u+=1
                continue
            o=rhs[i]/constraint[i][ind]
            if o>0 and o<min1:
                min1=o
                r=i
                p=0
            elif o==min1:
                p=1
        # degenerable
        if p==1:
            print("\nIt is Degenerable.\n")
            return
        # unbounded
        if u==m:
            print("\nIt is Unbounded.\n")
            return
        pivot=constraint[r][ind]
        for i in range(n+m):
            constraint[r][i]=constraint[r][i]/pivot
        rhs[r]=rhs[r]/pivot
        basicvb[r]=ind
        for i in range(m):
            print("x",basicvb[i]+1,"    | ",sep="",end="  ")
            if i==r:
                for j in range(n+m):
                    print(round(constraint[i][j],2),end="  ")
                print(round(rhs[i],2))
            else:
                l=constraint[i][ind]
                for j in range(n+m):
                    constraint[i][j]-=constraint[r][j]*l
                    print(round(constraint[i][j],2),end="  ")
                rhs[i]=rhs[i]-rhs[r]*l
                print(round(rhs[i],2))
        cz=[]
        ind=-1
        val=0
        for i in range(n+m):
            y=0
            for j in range(m):
                y+=bv[basicvb[j]]*constraint[j][i]
            x=bv[i]-y
            if x>0 and x>val:
                ind=i
                val=x            
            cz.append(x)
        y=0
        for i in range(m):
            y+=bv[basicvb[i]]*rhs[i]
        cz.append(y)
        print(s)
        print("cj-zj | ",end="  ")
        for i in cz:
            print(round(i,1),end="  ")
            
    print("\n",s1,sep="")

    print("\n",s1,sep="")
    if alop==1:
        print("\nIt has infinite number of solutions.\n")

    print("Optimal Solution: ",round(cz[-1],2))
    for i in range(m):
        a=round(rhs[i],2)
        print("x",basicvb[i]+1," = ",a,sep="")
    print("\n")

maximize()