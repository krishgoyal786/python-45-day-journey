profile = {
    "name": "Krish",
    "branch": "BTech CSE",
    "goal": "Web Developer"
}

city = input("Enter your city: ")
profile["city"] = city

print("--- PROFILE ---")
for key, value in profile.items():
    print(f"{key}: {value}")
