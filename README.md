# DAY-6-PYTHON-CHALLANGES
ALGORITHM 
Step 1: Start

Step 2: Read transaction amounts and store them in a list

Step 3: Initialize a dictionary with keys: normal, large, high_risk, invalid and assign empty lists

Step 4: For each transaction t in the list:
    a) If t ≤ 0, add it to invalid
    b) Else if t ≤ 500, add it to normal
    c) Else if t ≤ 2000, add it to large
    d) Else add it to high_risk

Step 5: Filter valid transactions (transactions greater than 0)

Step 6: Calculate total transaction value

Step 7: Count total number of transactions

Step 8: If number of high-risk transactions ≥ 3, set risk as High Risk

Step 9: Else if total transaction value > 5000 OR number of transactions > 5, set risk as Moderate Risk

Step 10: Else set risk as Low Risk

Step 11: Store total, count, and risk in a tuple

Step 12: Display categorized transactions, total value, number of transactions, and risk

Step 13: Stop
ADDITIONAL CASES 
Enter transactions: 200 1000

Categories: {'normal': [200], 'large': [1000], 'high_risk': [], 'invalid': []}
Total: 1200
Count: 2
 TEST CASE 2 
 Enter transactions: 3000 400 5000 500

Categories: {'normal': [400, 500], 'large': [], 'high_risk': [3000, 5000], 'invalid': []}
Total: 8900
Count: 4
Risk: Moderate Risk
REFELECTION LOGIC
In this program, I decided to prioritize high-risk transactions while determining the final risk level. If there are three or more high-risk transactions, I directly classify it as High Risk because it strongly indicates suspicious activity. I also used conditions like total spending greater than 5000 and more than five transactions to assign Moderate Risk, as they show unusual behavior but are less critical. Additionally, I used list comprehension to calculate the total of valid transactions in a simple and efficient way. This logic helped me keep the program clear, organized, and effective in detecting risk patterns.
