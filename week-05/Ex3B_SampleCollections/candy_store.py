#Author: Maream Aldoori
#Data Analytics

#Creating two tuples(a list that can't be edited)
candy = ("Gummy Bears", "Cotton Candy", "Taffy")
flavors = ("Strawberry", "Raspberry", "Mango")

#Creating a set for candy combinations
candy_combinations = {
    flavors[0] + " " + candy[0],
    flavors[1] + " " + candy[1],
    flavors[2] + " " + candy[2]
}

#Printing candy options for the day
print("Today's candy options include:")
print(candy_combinations)
# I noticed that the order of the candy combinations changed when I ran the code again .
