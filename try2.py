class Actor:
     """Define the actor class"""
     def __init__(self, first_name, last_name, birthday, total_films, oscar_nominations, oscar_wins):
          self.first_name = first_name
          self.last_name = last_name
          self.birthday = birthday
          self.total_films = total_films
          self.oscar_nominations = oscar_nominations
          self.oscar_wins = oscar_wins
     
helen = Actor("Helen", "Mirren", "July 26", 80, 4, 1)
tom = Actor("Tom", "Hanks", "July 9", 76, 5, 2)  
print(helen.first_name, helen.last_name)
print(tom.first_name, tom.last_name)