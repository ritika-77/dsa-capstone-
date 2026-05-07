from profiles import UserProfiles
from network_graph import SocialGraph
from algorithms import bfs_shortest_path, dfs_depth
from sorting import friend_suggestions

profiles = UserProfiles()
graph = SocialGraph()

# Demo Users
profiles.add_user("u1", "Ritika", 20, ["tech", "music", "sports"])
profiles.add_user("u2", "Aman", 21, ["movies", "tech"])
profiles.add_user("u3", "Simran", 22, ["music", "dance"])
profiles.add_user("u4", "Rahul", 20, ["sports", "fitness"])
profiles.add_user("u5", "Priya", 19, ["tech", "gaming"])
profiles.add_user("u6", "Karan", 23, ["travel", "music"])

# Add users to graph
for uid in profiles.users:
    graph.add_user(uid)

# Friendships
graph.add_friendship("u1", "u2")
graph.add_friendship("u1", "u3")
graph.add_friendship("u2", "u4")
graph.add_friendship("u3", "u5")
graph.add_friendship("u4", "u5")
graph.add_friendship("u5", "u6")
graph.add_friendship("u2", "u6")
graph.add_friendship("u3", "u4")

while True:

    print("\n===== SOCIAL NETWORK EXPLORER =====")
    print("1. Add User")
    print("2. View User Profile")
    print("3. Update User Profile")
    print("4. Add Friendship")
    print("5. Remove Friendship")
    print("6. Show Friends")
    print("7. BFS Shortest Path")
    print("8. DFS Friends of Friends")
    print("9. Friend Suggestions")
    print("10. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        uid = input("Enter User ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        interests = input("Enter interests separated by comma: ").split(",")

        profiles.add_user(uid, name, age, interests)
        graph.add_user(uid)

    elif choice == "2":

        uid = input("Enter User ID: ")
        profiles.get_user_profile(uid)

    elif choice == "3":

        uid = input("Enter User ID: ")
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        interests = input("Enter interests separated by comma: ").split(",")

        profiles.update_user_profile(uid, name, age, interests)

    elif choice == "4":

        u1 = input("Enter first user: ")
        u2 = input("Enter second user: ")

        graph.add_friendship(u1, u2)

    elif choice == "5":

        u1 = input("Enter first user: ")
        u2 = input("Enter second user: ")

        graph.remove_friendship(u1, u2)

    elif choice == "6":

        uid = input("Enter User ID: ")
        graph.get_friends(uid)

    elif choice == "7":

        start = input("Start User: ")
        end = input("End User: ")

        path = bfs_shortest_path(graph.graph, start, end)

        if path:
            print("Shortest Path:", path)
        else:
            print("No path found!")

    elif choice == "8":

        start = input("Enter Start User: ")
        depth = int(input("Enter Depth: "))

        result = dfs_depth(graph.graph, start, depth)

        print("Reachable Users:", result)

    elif choice == "9":

        uid = input("Enter User ID: ")

        suggestions = friend_suggestions(uid, profiles, graph)

        print("\nTop Friend Suggestions")

        for user, score in suggestions:
            print(user, "Score:", score)

    elif choice == "10":

        print("Exiting...")
        break

    else:
        print("Invalid Choice!")