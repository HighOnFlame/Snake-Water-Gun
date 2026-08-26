import random

'''
1 for snake
2 for water 
3 for Gun

'''

Computer = random.choice([1,2,3])
youStr = input("Enter your Choice: ")

YouDict= {"s": 1,
          "w": 2,
          "g":3
}

ReverseDic = {1:"Snake",
              2:"Water",
              3:"Gun"
}

You = YouDict[youStr]

#untill now, we have two numbers, You and Computer

print(f"You choose {ReverseDic[You]} \nComputer Choose {ReverseDic[Computer]}")

if(Computer==You):
    print("Its a draw")
    
else:

        
    # if(Computer == 2 and You == 1):  (Computer-you)=1
    #     print("You Win")
    
    # elif(Computer == 2 and You == 3): (Computer-you)=-1
    #     print("You Loose")
    
    # elif(Computer == 1 and You == 2): (Computer-you)=-1
    #     print("You Loose")
    
    # elif(Computer == 1 and You == 3): (Computer-you)=-2
    #     print("You Win")
    
    # elif(Computer == 3 and You == 1): (Computer-you)=2
    #     print("You Loose")
    
    # elif(Computer == 3 and You == 2): (Computer-you)=1
    #     print("You Win")

    # else:
    #     print("Something Went Wrong")
    
    if((Computer-You) == 1 or (Computer-You) == -2):
            print("You Win")
            
    else:
        print("You Lose")
            