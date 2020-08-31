print("Welcome to Hacking Academy!")
print("You are a hacker and attempting to hack Jonak's Smart Phone")
input(" Press enter to continue...")
print("You know he is 13 years old and like Dogs and is a 'Student' + 'Game Devloper'")
input(" Press enter to continue...")
print(" ")

raw = input("Enter the Password: ")  

password=raw.lower()    # any input typed will become lower case 
                        # 'lower' is an in-built method 
attempt=0

while password != 'juman8':    # When password is 'bob' this will break 
   print("Access Denied")   # the while loop and then the next line 
   attempt+=1               # of code will play eg: print ("Access granted")
   

   if attempt == 1:
      print(" Tip(It has 5 letters)")

   if attempt == 3:
      print(" Tip(Begins with a 'J')")

   if attempt == 5:
      print(" Tip( Relates to his name)")

   if attempt == 8:
       print("Too many attempts!")
       input("press enter to quit!")
       quit()

   raw = input("Enter the Password: ")

   password=raw.lower()     
       
   
print("Access granted")
   

input("press enter to exit")# In theory you can click any button to exit
quit()

      # Examples of Python operators  
      
      # != is not equal 
      # += add
      # -= minus
      # == equals
      # > Greater than
      # < less than
      # >= Greater than or equal to
      # <= Less than or equal to 
      
