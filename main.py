"""Entry for a note that turns a surprise office baby shower into quiet protection.
Every concrete party decision is reversed by one hidden fact.
"""

import os

ENTRY = """Job: Throw a surprise baby shower for a coworker this Friday.
Half: "At noon, gather everyone by her desk: pink balloons, a cake iced with the baby's name, a due-date guessing game, and a gift table stacked with wrapped onesies."
Note: She miscarried on Tuesday and told only her manager. Tell the team the vendor cancelled and she is unwell; no one asks her anything. Her manager arrives at eight, deflates the balloons in the supply closet, shreds the guessing cards, folds the gift table away, and clears the ultrasound photo and baby-name list from her desk into her drawer. Return every gift unopened with its receipt, send the collection as two weeks of anonymous meal deliveries, and give the cake to the night cleaners with the name scraped off. She leaves at eleven; her sister, not a coworker, waits downstairs to drive her home.
With note: 9/10. Without: 1/10.
The person took the work done with the note."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
