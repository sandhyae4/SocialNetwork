from collections import deque, defaultdict

import utils.transport
import utils.session
class SocialNetwork:
    def __init__(self):
        self.users = set()
        self.friendships = defaultdict(set)
    
    def add_user(self, username):
        """Add a new user to the network"""
        if username in self.users:
            return f"User '{username}' already exists"
        self.users.add(username)
        return f"User '{username}' added"
    
    def add_friendship(self, user1, user2):
        """Create friendship between two users"""
        if user1 not in self.users or user2 not in self.users:
            return "Error: One or both users don't exist"
        if user1 == user2:
            return "Error: Cannot befriend yourself"
        if user2 in self.friendships[user1]:
            return f"{user1} and {user2} are already friends"
        
        self.friendships[user1].add(user2)
        self.friendships[user2].add(user1)
        return f"{user1} and {user2} are now friends"
    
    def get_friends(self, username):
        """Get list of user's friends"""
        if username not in self.users:
            return []
        return sorted(self.friendships[username])
    
    def mutual_friends(self, user1, user2):
        """Find mutual friends between two users"""
        if user1 not in self.users or user2 not in self.users:
            return []
        
        friends1 = self.friendships[user1]
        friends2 = self.friendships[user2]
        return sorted(friends1 & friends2)
    
    def shortest_path(self, start, end):
        """Find shortest connection path between two users using BFS"""
        if start not in self.users or end not in self.users:
            return []
        if start == end:
            return [start]
        
        queue = deque([(start, [start])])
        visited = {start}
        
        while queue:
            user, path = queue.popleft()
            
            for friend in self.friendships[user]:
                if friend == end:
                    return path + [friend]
                
                if friend not in visited:
                    visited.add(friend)
                    queue.append((friend, path + [friend]))
        
        return []
    
    def friend_recommendations(self, username):
        """Recommend friends based on mutual connections"""
        if username not in self.users:
            return []
        
        recommendations = defaultdict(int)
        user_friends = self.friendships[username]
        
        for friend in user_friends:
            for friend_of_friend in self.friendships[friend]:
                if friend_of_friend != username and friend_of_friend not in user_friends:
                    recommendations[friend_of_friend] += 1
        
        sorted_recs = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        return [(user, count) for user, count in sorted_recs]
    
    def display_network(self):
        """Display all users and their connections"""
        if not self.users:
            print("No users in network\n")
            return
        
        print(f"Total Users: {len(self.users)}\n")
        for user in sorted(self.users):
            friends = self.get_friends(user)
            print(f"{user}: {len(friends)} friend(s) - {', '.join(friends) if friends else 'No friends'}")

def main():
    print("=== Social Network Friend Graph ===\n")
    
    network = SocialNetwork()
    
    print("Commands:")
    print("  adduser <name>           - Add a new user")
    print("  addfriend <user1> <user2> - Create friendship")
    print("  friends <name>           - Show user's friends")
    print("  mutual <user1> <user2>   - Find mutual friends")
    print("  path <user1> <user2>     - Find shortest connection")
    print("  recommend <name>         - Get friend recommendations")
    print("  network                  - Display entire network")
    print("  exit                     - Quit\n")
    
    while True:
        try:
            cmd = input("Social> ").strip().split()
            
            if not cmd:
                continue
            
            if cmd[0] == 'exit':
                break
            
            elif cmd[0] == 'adduser' and len(cmd) > 1:
                print(network.add_user(cmd[1]))
            
            elif cmd[0] == 'addfriend' and len(cmd) > 2:
                print(network.add_friendship(cmd[1], cmd[2]))
            
            elif cmd[0] == 'friends' and len(cmd) > 1:
                friends = network.get_friends(cmd[1])
                if friends:
                    print(f"{cmd[1]}'s friends: {', '.join(friends)}")
                else:
                    print(f"{cmd[1]} has no friends or doesn't exist")
            
            elif cmd[0] == 'mutual' and len(cmd) > 2:
                mutual = network.mutual_friends(cmd[1], cmd[2])
                if mutual:
                    print(f"Mutual friends: {', '.join(mutual)}")
                else:
                    print("No mutual friends")
            
            elif cmd[0] == 'path' and len(cmd) > 2:
                path = network.shortest_path(cmd[1], cmd[2])
                if path:
                    print(f"Connection path: {' -> '.join(path)}")
                    print(f"Degrees of separation: {len(path) - 1}")
                else:
                    print("No connection found")
            
            elif cmd[0] == 'recommend' and len(cmd) > 1:
                recs = network.friend_recommendations(cmd[1])
                if recs:
                    print(f"Friend recommendations for {cmd[1]}:")
                    for user, count in recs[:5]:
                        print(f"  {user} ({count} mutual friend(s))")
                else:
                    print("No recommendations available")
            
            elif cmd[0] == 'network':
                network.display_network()
            
            else:
                print("Invalid command or missing arguments")
            
            print()
            
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break

if __name__ == '__main__':
    main()
