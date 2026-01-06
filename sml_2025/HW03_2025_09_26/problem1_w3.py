import numpy as np
import matplotlib.pyplot as plt

import re

import csv 

# I initially had a problem where it would give me 
# a band of lines on the graph, but I fixed it by
# ensuring that I only take one value per maturity

def read_csv(file_path):
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        data = [row for row in reader]
    return data

test = read_csv("C:/Users/ramah/OneDrive/Desktop/Jacobs University Files/Semester 5/SMFM/sml_2025/HW03_2025_09_26/data.csv")
header = test[0]
print(header)


header = test[0]
rows = test[1:]

#  Identify columns 
datatype_idx = header.index("DATA_TYPE_FM")
rate_idx = header.index("OBS_VALUE")

# Parse maturity function using regex 
def parse_maturity(code):
    y_match = re.search(r'(\d+)Y', code)
    m_match = re.search(r'(\d+)M', code)
    years = int(y_match.group(1)) if y_match else 0
    months = int(m_match.group(1)) if m_match else 0
    return years + months / 12

# Filter for SR_* and collect one value per maturity
maturity_map = {}
for row in rows:
    code = row[datatype_idx]
    if not code.startswith("SR_"):
        continue
    
    maturity = parse_maturity(code)
    rate = float(row[rate_idx])

    # Only keep first occurrence for each maturity
    if maturity not in maturity_map:
        maturity_map[maturity] = rate

# Step 5: Sort and plot 
maturities = sorted(maturity_map.keys()) # sort wrt maturity
rates = [maturity_map[m] for m in maturities]

plt.figure(figsize=(8, 5))
plt.plot(maturities, rates, marker='o', color='blue', linewidth=1.8)
plt.title("Spot Yield Curve")
plt.xlabel("Maturity (years)")
plt.ylabel("Spot Rate (%)")
plt.grid(True)
plt.show()
