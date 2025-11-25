def multiply(x,y):
  print("multiplication : ",x*y)
  return
def floordivision(n1,n2):
  print("Floordivision : ",n1//n2)
  return
def mod(a,b):
  print("modulous: ",a%b)
  return


print('''
1.mulitiplication
2.floordivision
3.moduloo
''')

choice = int(input("enter your choice: "))
n1=int(input("enter the first number: "))
n2=int(input("enter the second number: "))

while choice!=0:
  if choice==1:
    multiply(n1,n2)
    break
  elif choice==2:
      floordivision(n1,n2)
      break
  elif choice==3:
      mod(n1,n2)
      break
  else:
      print("invalid choice")