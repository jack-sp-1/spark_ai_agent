from skill_loader import discover_skills, load_skill


# Test 1: Discover available skills
skills = discover_skills()

print("AVAILABLE SKILLS")
print("=" * 50)

for skill in skills:
    print(skill["name"])
    print(skill["description"])
    print()


# Test 2: Load a specific skill
print("\nLOADING SPARK OPTIMIZATION SKILL")
print("=" * 50)

content = load_skill("spark_optimization")

print(content)