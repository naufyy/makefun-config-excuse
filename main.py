"""Entry for u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.

One line: the agent's excuse for a 400-line config that only prints
hello world. The joke lands on hello world as a demanding tenant.
"""

import os

TEXT = "Hello world kept asking where it lived, so I wrote it a 400-line config with a postcode, a doorbell, and a very strict dress code."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
