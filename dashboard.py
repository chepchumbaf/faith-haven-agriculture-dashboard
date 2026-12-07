import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Faith Haven Agriculture Dataset
df = pd.read_csv('farm_data.csv')

print("=" * 60)
print("      FAITH HAVEN AGRICULTURE - CLIMATE INSIGHTS ENGINE      ")
print("=" * 60)

# Calculate performance metrics for our strategies
pivot_strategy = df.groupby('Adaptation_Strategy')['Yield_Kg_Per_Acre'].mean().reset_index()

print("\n[INSIGHT 1] Average Yield by Climate Adaptation Strategy:")
print(pivot_strategy.to_string(index=False))

# ----------------------------------------------------
# VISUAL GRAPH GENERATION FEATURE
# ----------------------------------------------------
print("\n[Phase 2] Generating Visual Analytics Chart...")

# Create a graph plot window size (Width: 8 inches, Height: 5 inches)
plt.figure(figsize=(8, 5))

# Build a bar chart with custom colors
plt.bar(
    pivot_strategy['Adaptation_Strategy'], 
    pivot_strategy['Yield_Kg_Per_Acre'], 
    color=['#2b6cb0', '#319795', '#d69e2e', '#38a169']
)

# Add clear business labels and titles
plt.title('Effect of Climate Adaptation Strategies on Crop Yields', fontsize=12, fontweight='bold', pad=15)
plt.xlabel('Climate Adaptation Strategy Applied', fontsize=10, fontweight='bold')
plt.ylabel('Average Crop Yield (Kg Per Acre)', fontsize=10, fontweight='bold')
plt.grid(axis='y', linestyle='--', alpha=0.5)  # Add soft gridlines

# Adjust layout spacing to ensure no text labels get cut off
plt.tight_layout()

# Save the visual chart as a permanent PNG image file on your laptop
chart_filename = "Crop_Yield_Analytics.png"
plt.savefig(chart_filename, dpi=300)
print(f"SUCCESS: Chart generated and saved as '{chart_filename}'!")

# Display the live window pop-up graph on your screen
plt.show()