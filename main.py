"""The 2027 Chaos Forecast Open entry.

One vivid, specific line forecasting the chaos of 2027: buying
a bag of rice on a payment plan, split into four easy installments.
"""

import os

CHAOS_CALL = (
    "By 2027, a bag of rice will come with a payment plan - the "
    "grocery app chopped it into four easy installments."
)

# The forecast has to fit in 140 characters and actually be there.
if len(CHAOS_CALL) == 0 or len(CHAOS_CALL) > 140:
    raise SystemExit("chaos forecast must be 1-140 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as dest:
    dest.write(CHAOS_CALL)
