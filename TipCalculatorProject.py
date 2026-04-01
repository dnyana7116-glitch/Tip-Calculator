print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip_money=(bill*tip)/100
Share_divided=(bill+tip_money)/people
print("Each person must pay :"+str(round(Share_divided,2)))
