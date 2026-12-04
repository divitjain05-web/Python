total_chores=6
original_count=total_chores
print("Total chores to complete:", original_count)
completed_count=0
chore_num=1
while chore_num<=total_chores:
    if chore_num==1:
     next_chore="Make the bed"
    elif chore_num==2:  
     next_chore="Wash the dishes"
    elif chore_num==3:
     next_chore="Vacuum the living room"
    elif chore_num==4:
     next_chore="Take out the trash"
    elif chore_num==5:
     next_chore="Do the laundry"
    else:
     next_chore="Water the plants"
    ans=input(f"Have you finished the chore: {next_chore}? (yes/no): ")
    if ans=="yes":
            completed_count+=1
            chore_num+=1
            print("Great job! You have completed", completed_count, "out of", original_count, "chores.")
    else:
      print("Let's finish it up!")
    print("Total remaining chores:",total_chores-completed_count)
    print( )
print("All chores completed! You did a great job!")