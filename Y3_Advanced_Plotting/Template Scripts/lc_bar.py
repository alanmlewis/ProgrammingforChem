# Load necessary libraries
import matplotlib.pyplot as plt
import pandas as pd

# Create a figure
fig = plt.figure()
# Specify that we are making a 3D figure
ax = fig.add_subplot(projection='3d')
ax.set_box_aspect((7,4,4))

# Read data using pandas, as it contains mixed data types (numbers and strings)
tc_values = pd.read_csv('Tm.csv')

# Replace the words "No Data" with 0, so no bar is drawn there.
tc_values.replace('No Data',0,inplace=True)

# Loop over each column of data
cs = ["C8",'C9','C10']
for i, c in enumerate(cs):
    # Add a set of bars for each column of data
    # The argument left specifies what to put on the x axis
    # astype(float) converts all values to numbers.
    ax.bar(left=tc_values['Anion'], height=tc_values[c].astype(float), zs=i, zdir='y',alpha=0.5)

# Label each axis
ax.set_xlabel('Anion')
ax.set_ylabel('Number of C atoms')
ax.set_zlabel('Temp / $^\circ$C')

# Set the z axis labels 
ax.set_yticks(range(len(cs)), labels=range(8,11))

# Save the figure. bbox_inches sets the borders automatically, and dpi sets the resolution of the image
plt.savefig('3d_bar_chart.png', bbox_inches='tight',dpi=500)
