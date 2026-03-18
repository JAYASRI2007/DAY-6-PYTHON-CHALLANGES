# Input
transactions = list(map(int, input("Enter transactions: ").split()))

# Dictionary
d = {"normal": [], "large": [], "high_risk": [], "invalid": []}

# Classification
for t in transactions:
    if t <= 0:
        d["invalid"].append(t)
    elif t <= 500:
        d["normal"].append(t)
    elif t <= 2000:
        d["large"].append(t)
    else:
        d["high_risk"].append(t)

# Simple calculations
total = sum([t for t in transactions if t > 0])  # list comprehension
count = len(transactions)

# Conditions
if len(d["high_risk"]) >= 3:
    risk = "High Risk"
elif total > 5000 or count > 5:
    risk = "Moderate Risk"
else:
    risk = "Low Risk"

# Tuple
summary = (total, count, risk)

# Output
print("\nCategories:", d)
print("Total:", summary[0])
print("Count:", summary[1])
print("Risk:", summary[2])