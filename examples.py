
from checker import check_answer

reference = """
Customers can return products within 30 days.
Products must be unused and have the original receipt.
"""

answer = """
Customers can return products within 30 days.
Products must have the original receipt.
Refunds are processed within 5 business days.
"""

results = check_answer(reference, answer)

for result in results:
    print(result["claim"])
    print("Verdict:", result["verdict"])
    print()
