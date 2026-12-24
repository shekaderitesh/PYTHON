Age = int(input("Enter your age : "))
 
if((Age >= 0) and (Age <= 10)):
    print("Ticket Price : FREE")
elif((Age >= 11) and (Age <= 40)):
    print("Ticlet price : 1000")
elif((Age >= 41) and (Age<=65)):    
    print("Ticlet price : 700")
else: 
    print ("Ticket price : 500")