# -*- coding: utf-8 -*-
"""
Created on Wed Apr 16 11:01:51 2025

@author: Stanislav
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# --- 1. Define Parameters and Well Data ---
# You'll likely get these from your simulations or input data
thermal_radius = 50  # Example thermal radius (meters)

well_locations = {
    'W1': (0, 0),
    'C1': (150, 0),
    'W2': (0, 100),
    'C2': (150, 100),
    'W3': (75, 50)  # Adding an extra well
}

well_types = {
    'W1': 'warm',
    'C1': 'cold',
    'W2': 'warm',
    'C2': 'cold',
    'W3': 'warm'
}

# Example simulation results (replace with your actual data)
temperature_anomalies = {
    'W1': 30,  # Temperature difference from ambient (positive for warm)
    'C1': -25, # Temperature difference from ambient (negative for cold)
    'W2': 35,
    'C2': -20,
    'W3': 28
}

flow_rates = {
    'W1': 10,  # Example flow rates
    'C1': 12,
    'W2': 9,
    'C2': 11,
    'W3': 15
}

# --- 2. Function to Calculate Distances ---
def calculate_distance(well1_coords, well2_coords):
    """Calculates the Euclidean distance between two wells."""
    x1, y1 = well1_coords
    x2, y2 = well2_coords
    distance = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance

# --- 3. Function to Analyze Well Distances ---
def analyze_well_distances(well_locations, well_types):
    """Analyzes distances between wells based on their types."""
    distances = {'opposite': [], 'same': {'warm': [], 'cold': []}}
    well_names = list(well_locations.keys())

    for i in range(len(well_names)):
        for j in range(i + 1, len(well_names)):
            well1_name = well_names[i]
            well2_name = well_names[j]
            dist = calculate_distance(well_locations[well1_name], well_locations[well2_name])

            type1 = well_types[well1_name]
            type2 = well_types[well2_name]

            if type1 != type2:
                distances['opposite'].append(dist)
            else:
                distances['same'][type1].append(dist)
    return distances

distance_results = analyze_well_distances(well_locations, well_types)
print("Distance Analysis:")
print(f"  Opposite Well Distances: {distance_results['opposite']}")
print(f"  Same Well Distances (warm): {distance_results['same']['warm']}")
print(f"  Same Well Distances (cold): {distance_results['same']['cold']}")

# --- 4. Visualization ---
plt.figure(figsize=(10, 8))
plt.title("ATES Well Positioning and Results")
plt.xlabel("X-coordinate (m)")
plt.ylabel("Y-coordinate (m)")
plt.grid(True)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

# Plot wells
for name, coords in well_locations.items():
    x, y = coords
    well_type = well_types[name]
    temp_anomaly = temperature_anomalies.get(name, 0)
    flow_rate = flow_rates.get(name, 0)

    if well_type == 'warm':
        color = 'red'
    else:
        color = 'blue'

    # Scale marker size by flow rate (optional)
    marker_size = 100 + flow_rate * 20

    plt.scatter(x, y, color=color, s=marker_size, alpha=0.7, label=f'{name} ({well_type})' if name not in plt.gca().get_legend_handles_labels()[1] else "")
    plt.annotate(f'{name}\nΔT={temp_anomaly}°C\nQ={flow_rate} m³/h', (x + 5, y + 5), fontsize=8)

    # Plot thermal radius circles
    circle = plt.Circle(coords, thermal_radius, color=color, alpha=0.15, label='Thermal Radius' if 'Thermal Radius' not in plt.gca().get_legend_handles_labels()[1] else "")
    plt.gca().add_patch(circle)

# Add legend
plt.legend()

# --- 5. Display Additional Results on the Plot (Optional) ---
text_str = f"Thermal Radius (R_th): {thermal_radius} m\n\n"
text_str += "Minimum Distance (Guideline): {:.2f} m\n".format(3 * thermal_radius)

# Add average opposite and same well distances
if distance_results['opposite']:
    text_str += f"Avg. Opposite Well Distance (D_opposite): {np.mean(distance_results['opposite']):.2f} m\n"
if distance_results['same']['warm']:
    text_str += f"Avg. Same Well Distance (warm) (D_same_warm): {np.mean(distance_results['same']['warm']):.2f} m\n"
if distance_results['same']['cold']:
    text_str += f"Avg. Same Well Distance (cold) (D_same_cold): {np.mean(distance_results['same']['cold']):.2f} m\n"

# Place the text box
plt.text(0.05, 0.95, text_str, transform=plt.gca().transAxes, fontsize=9,
        verticalalignment='top', bbox=dict(facecolor='white', alpha=0.7, edgecolor='gray'))

plt.gca().set_aspect('equal', adjustable='box') # Ensure circles look like circles
plt.tight_layout()

title_text = plt.title("ATES Well Positioning and Results", fontsize=12)
plot_title = title_text.get_text()
filename = plot_title.replace(" ", "_").replace(":", "").replace("/", "-") + ".tiff"
folder_path = Path(r"C:\Users\Stanislav\Vrije Universiteit Brussel\OPTIMESH-VUB - Documents\Stas thesis\diagrams")
full_path = folder_path / filename
plt.savefig(full_path, format="tiff", dpi=300)

plt.show()