# Maream Aldoori
# Data Analytics

#creating a list with movie names
movies = ['Mama Mia', "Home Alone", "Titanic", "Dumb and Dumber", "The Christmas Chronicles"]

#printing descriptive statment using len()
print(f"The movie list includes my top {len(movies)} favorite movies")

#printing using sorted
print(sorted(movies))
print(movies) #The original list stays in the order I entered it.

#Sorting the original list using .sort()
movies.sort()
print(movies) #using .sort also prints in an alphbetical order

#Adding a movie to the list
movies.append("The Great Gatsby")

#Printing the updated list
print(f"The movie list includes my top {len(movies)} favorite movies")
print(movies)

