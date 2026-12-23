"""
Module: farming_diary
This script simulates a farming diary where different crops (corn and rice) are grown, watered,
and checked for ripeness.
"""

from farm.corn import Corn
from farm.rice import Rice


print("\n\n📝 Day One: Corn")

# 1. Instantiate a corn crop
corn=Corn()
pass  # YOUR CODE HERE

# 2. Water the corn crop
corn.water()
pass  # YOUR CODE HERE

# 3. Print "The corn crop produced ## grains"
print(f"The corn crop produced {corn.grains} grains")
pass  # YOUR CODE HERE

# 4. Print "The corn crop is ripe" or "The corn crop is not ripe"
if corn.ripe():
    print("The corn is ripe")
else:
    print("The corn is not ripe")
pass  # YOUR CODE HERE

print("\n\n📝 Day Two: Rice")

# 1. Instantiate a rice crop
rice=Rice()
pass  # YOUR CODE HERE

# 2. Water the rice crop
rice.water()
pass  # YOUR CODE HERE

# 3. Transplant the rice crop
rice.transplant()
pass  # YOUR CODE HERE

# 4. Print "The rice crop produced ## grains"
print(f"The rice crop produced {rice.grains} grains")
pass  # YOUR CODE HERE

# 5. Print "The rice crop is ripe" or "The rice crop is not ripe"
if rice.ripe():
    print("The rice crop is ripe")
else:
    print("The rice crop is not ripe")
pass  # YOUR CODE HERE
