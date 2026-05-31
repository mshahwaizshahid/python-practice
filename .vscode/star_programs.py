"""
     *
    ***
   *****
  *******
 *********
***********    
                  """

num=int(input("Ënter value for star pattern: "))
for i in range(1,num+1):
    print(" "*(num-i),end="")
    print("*"*(2*i-1),end="")
    print("")

print("Next Pattern")

"""
*
**
***
****   
       """

for j in range(1,num+1):
        
        print("*"*(j),end="")
        print("")

print("Next Pattern")

"""

****
*  *
****

"""
for k in range(1,num+1):
      
      if (k==1 or k==num):
             print("*"*num,end="")
      else:
            print("*",end="")
            print(" "*(num-2),end="")
            print("*")    
      print("")          
            
     
      