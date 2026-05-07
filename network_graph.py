class SocialGraph:
    def __init__(self):
        self.graph = {}

    def add_user(self, user_id):
        if user_id not in self.graph:
            self.graph[user_id] = []

    def add_friendship(self, user1, user2):
        if user1 not in self.graph or user2 not in self.graph:
            print("One or both users do not exist!")
            return

        if user2 not in self.graph[user1]:
            self.graph[user1].append(user2)

        if user1 not in self.graph[user2]:
            self.graph[user2].append(user1)

        print("Friendship added!")

    def remove_friendship(self, user1, user2):
        if user2 in self.graph[user1]:
            self.graph[user1].remove(user2)

        if user1 in self.graph[user2]:
            self.graph[user2].remove(user1)

        print("Friendship removed!")

    def get_friends(self, user_id):
        if user_id not in self.graph:
            print("User not found!")
            return

        print("Friends of", user_id, ":", self.graph[user_id])