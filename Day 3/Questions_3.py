# Use the random module to print 3 random numbers between 1 & 100

import random
for i in range(3):
    print(random.randint(1,100), end = " ")
print()
# Print only current year using datetime module
import datetime
print(f"Today's Year: {datetime.datetime.now().year}")

