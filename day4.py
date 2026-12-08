leads = [
    {"name": "Arjun Kapoor", "budget": 1200, "status": "qualified"},
    {"name": "Neha Sharma", "budget": 350, "status": "new"},
    {"name": "Vikram Singh", "budget": 800, "status": "qualified"},
    {"name": "Ananya Roy", "budget": 250, "status": "new"},
    {"name": "Kabir Mehta", "budget": 1500, "status": "qualified"},
    {"name": "Rohan Das", "budget": 600, "status": "qualified"}
]


high_value_leads = [lead for lead in leads if lead["budget"]>= 500]
high_value_leads = sorted(high_value_leads, key=lambda x: x["budget"], reverse=True)

#print("high_value_leads:", high_value_leads,)

for rank, lead in enumerate(high_value_leads, start=1):
    print(f"{rank}. {lead['name']} - ${lead['budget']} ({lead['status']})")
