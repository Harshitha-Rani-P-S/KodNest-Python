percentage=int(input())
active_backlogs=int(input())

if percentage>=60 and active_backlogs==0:
    print("Eligible")
else:
    print("Not Eligible")