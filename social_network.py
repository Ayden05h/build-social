class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        self.name = name
        self.friends = []
    
    def add_friend(self, friend):
        if friend not in self.friends:
            self.friends.append(friend)

class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    def __init__(self):
        self.people = {}

    def add_person(self, name):
        if name not in self.people:
            self.people[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        # Check if both people exist
        if person1_name not in self.people:
            print(f"Friendship cannot be created: {person1_name} does not exist.")
            return
        if person2_name not in self.people:
            print(f"Friendship cannot be created: {person2_name} does not exist.")
            return

        # Add friendship (bidirectional)
        person1 = self.people[person1_name]
        person2 = self.people[person2_name]
        person1.add_friend(person2)
        person2.add_friend(person1)

    def print_network(self):
        for person in self.people.values():
            friend_names = [friend.name for friend in person.friends]
            if friend_names:
                print(f"{person.name} is friends with: {', '.join(friend_names)}")
            else:
                print(f"{person.name} has no friends")
    


# Test your code here
network = SocialNetwork()

network.add_person("Ayden")
network.add_person("Beefcake")
network.add_person("Austin")
network.add_person("Drake")
network.add_person("Jace")
network.add_person("Dave")

network.add_friendship("Ayden", "Beefcake")
network.add_friendship("Ayden", "Austin")
network.add_friendship("Beefcake", "Drake")
network.add_friendship("Beefcake", "Dave")
network.add_friendship("Austin", "Drake")
network.add_friendship("Austin", "Dave")
network.add_friendship("Drake", "Jace")
network.add_friendship("Jace", "Chris")  # Chris is not in the network
network.add_friendship("Dave", "Ayden")

network.print_network()

"""
Design memo
#1
- A grapgh is most suitable for showing off a social network due to it showing off the rekationshipo between model entities.
-Each individual person is represented as a node, the friendships are shown as edges that connect the nodes.
-This allows for easy visualization of connections and relationships between people in the network due to people being allowed to have multiple friends.
-#2
- using a list or a tree structure would not be as effective. A very simple list can store names but would not show relationships between people. it would not be as affective to search for specific peoples friends.
- A tree structure is more hierarchical and would not accurately represent the bidirectional nature of friendships in a social network.
-#3
- During the implementation, I learned about the importance of checking for the existence of entities before creating relationships between them. This is crucial to avoid errors and ensure data integrity within the social network.
- Additionally, I noticed some structural trade offs like using a dictionary to see names of a persons object, resulting in faster lookups compared to a list. printing the network required iterating through each person and their friends, which could be inefficient for very large networks.
- Overall, implementing this social network reinforced the significance of choosing appropriate data structures and handling relationships carefully in software design.
"""