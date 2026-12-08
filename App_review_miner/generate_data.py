
import csv
import random
import os
from datetime import date, timedelta

random.seed(42)

os.makedirs("data", exist_ok=True)

reviews = [
    "The app crashes whenever I open the profile page.",
    "Please add a dark mode feature.",
    "The app is very useful and easy to use.",
    "Login takes too much time.",
    "Please add support for multiple languages.",
    "The payment page shows an error.",
    "I love the latest update.",
    "Please add a download option for offline use.",
    "Notifications are not working properly.",
    "The app interface looks clean and simple.",
    "Search results are not accurate.",
    "Please add a fingerprint login option.",
    "The app freezes when I upload a photo.",
    "Customer support is very helpful.",
    "Please improve the loading speed.",
    "I cannot reset my password.",
    "Please add a reminder feature.",
    "The latest version works perfectly.",
    "The app closes unexpectedly.",
    "Please add a chat support option.",
    "The text is too small on my screen.",
    "I am unable to update my profile.",
    "Please provide more customization options.",
    "The app is excellent for daily use.",
    "Videos are buffering continuously.",
    "Please add a feature to export reports.",
    "The app is not compatible with my device.",
    "The design is attractive and user friendly.",
    "I want an option to change notification sounds.",
    "The app takes too long to start."
]

devices = ["Android", "iOS"]
versions = ["3.2.0", "3.3.0", "3.4.0", "3.4.1"]

with open("data/app_reviews.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "review_id",
        "app_version",
        "stars",
        "review_date",
        "review_text",
        "device"
    ])

    for i in range(1, 181):

        review_text = random.choice(reviews)

        # Generate a date within the last year
        review_date = date.today() - timedelta(
            days=random.randint(1, 365)
        )

        writer.writerow([
            f"REV{i:03d}",
            random.choice(versions),
            random.randint(1, 5),
            review_date.isoformat(),
            review_text,
            random.choice(devices)
        ])

print("SUCCESS! 180 app reviews created.")
print("File location: data/app_reviews.csv")
