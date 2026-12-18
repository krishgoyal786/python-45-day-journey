skills = ["Python", "HTML", "CSS"]

new_skill = input("Enter a new skill: ")
skills.append(new_skill)

print(f"Total skills: {len(skills)}")

for skill in skills:
    print("Skill:", skill)
