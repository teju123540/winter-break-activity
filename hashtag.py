
import re
from collections import Counter
from datetime import datetime, timedelta

posts = []

def add_post():
    time = input("Enter time (YYYY-MM-DD HH:MM): ")
    text = input("Enter post: ")

    timestamp = datetime.strptime(time, "%Y-%m-%d %H:%M")

    hashtags = re.findall(r'#\w+', text.lower())

    posts.append((timestamp, hashtags))

    # Remove posts older than 60 minutes
    cutoff = timestamp - timedelta(minutes=60)

    for post in posts[:]:
        if post[0] < cutoff:
            posts.remove(post)

    # Count hashtags
    count = Counter()

    for post in posts:
        count.update(post[1])

    # Display top 5 hashtags
    print("\nTrending Hashtags:")

    for tag, total in count.most_common(5):
        print(tag, ":", total)

while True:
    print("\n1. Add Post")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_post()
    elif choice == "2":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
