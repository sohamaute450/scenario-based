class Player:
    def __init__(self, name, jersey, runs):
        self.name = name
        self.jersey = jersey
        self.runs = runs

    def category(self):
        if self.runs >= 1000:
            return "Excellent"
        elif self.runs >= 500:
            return "Good"
        else:
            return "Average"


class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display_players(self):
        print("\n--- Cricket Team Players ---")

        for p in self.players:
            print("Name:", p.name)
            print("Jersey Number:", p.jersey)
            print("Runs:", p.runs)
            print("Category:", p.category())
            print("------------------------")


# Create team
team = Team()

# Add players
team.add_player(Player("Virat", 18, 1200))
team.add_player(Player("Rohit", 45, 900))
team.add_player(Player("Rahul", 1, 450))
team.add_player(Player("Hardik", 33, 300))

# Display all player details
team.display_players()
