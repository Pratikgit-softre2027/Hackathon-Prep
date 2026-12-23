# ১. লিস্ট (List) এবং ডিকশনারি (D
hackathon_team = [
    {"name": "Himanshu", "role": "Data Science & Backend"},
    {"name": "Rahul", "role": "Frontend & UI"},
    {"name": "Ananya", "role": "Pitching & Design"}
]

# ২. ফাংশন (Function) তৈরি করা
def show_team_details(team):
    print("--- Hackathon Team Roster ---")
    for member in team:
        print(f"Name: {member['name']} | Role: {member['role']}")

# ফাংশন কল করা
show_team_details(hackathon_team)

# ৩. নতুন মেম্বার যোগ করা (Li
new_member = {"name": "Sneha", "role": "Testing & Research"}
hackathon_team.append(new_member)

print(f"\nTotal Team Members: {len(hackathon_team)}")

