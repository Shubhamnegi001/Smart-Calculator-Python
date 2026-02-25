#SMART CALCULATOR WITH EXCEPTION HANDLING 

#menu 
def smartcalculator():
    
    
    while True:
            try:
                
                 
            
                 print("\n========== SMART CALCULATOR ========== ")
                 print("1. Addition. (+)")
                 print("2. Subtaction. (-)")
                 print("3. Multiplication. (*)")
                 print("4. Division. (/)")
                 print("5. Exit.")
         
                 choice = int(input("Enter Choice (1/5) : "))
                 if choice == 5:
                     print("Thank for using Smart Calculator..")
                     break
                 if choice not in [1, 2, 3, 4, 5]:
                     raise ValueError("Invalid number.")
                 
                 x = float(input("Enter First Number : "))
                 y = float(input("Enter Second Number : "))
                 if  choice == 1:
                     print("Result : ", x + y)
                 
                 elif choice == 2:
                     print("Result : ", x - y)
                 
                 elif choice == 3:
                     print("Result : ", x * y)
                 elif choice == 4:
                         print("Result : ", x / y)
            
    
            except ZeroDivisionError:
                print("ERROR : Can't divide by zero.")
                    
            except ValueError as ve:
                print("ERROR : ", ve)
            
            
            except Exception:
                print("Unexpected Error happen.")
            
            finally:
                print("Calculator Operation Successfull")



#now running the smart calculator 

smartcalculator()
        
    

        
