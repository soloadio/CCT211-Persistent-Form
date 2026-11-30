import os
import json

users = {
    "user1": [
        "password1",
        {
            "Spotify": {
                "cost": 9.99,
                "category": "Streaming & Entertainment",
                "repetition": 30,
                "start_date": "2023-01-01",
                "end_date": "2023-12-31"
            },
            "Amazon Prime": {
                "cost": 12.99,
                "category": "Shopping",
                "repetition": 365,
                "start_date": "2023-01-01",
                "end_date": None
            }
        }
    ],
    "user2": [
        "password2",
        {
            "Netflix": {
                "cost": 15.99,
                "category": "Streaming & Entertainment",
                "repetition": 30,
                "start_date": "2023-01-01",
                "end_date": "2023-12-31"
            }
        }
    ]
}

folder = os.path.dirname(__file__)
file_path = os.path.join(folder, 'database.json')

with open(file_path, "w") as db:
    json.dump(users, db, indent=4)
