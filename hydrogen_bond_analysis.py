import numpy as np
import matplotlib.pyplot as plt

# Function to read hydrogen bond number data from xvg file
def read_hbond_xvg(file_path):
    data = np.genfromtxt(file_path, skip_header=24)
    return data[:, 0], data[:, 1]  # Assuming first column is time and second column is hydrogen bond number

# List of file paths for hydrogen bond number xvg files
file_paths = ['hbond500c.xvg', 'hbondH.xvg', 'hbond500D.xvg']  # Update with your file paths
labels = ['cognate', 'Homogentisic acid', 'DHBA']  # Update with your desired labels

# Plotting
plt.figure(figsize=(5, 3))  # Adjust size as needed

for label, file_path in zip(labels, file_paths):
    time, hbond_number = read_hbond_xvg(file_path)
    plt.plot(time, hbond_number, label=label)  

plt.xlabel('Time (ns)')
plt.ylabel('Hydrogen Bond Number')

plt.legend()
plt.grid(False)  # Add grid lines if needed

plt.tight_layout()

# Display or save the plot
plt.show()  # Display the plot
# plt.savefig('hbond_number_plot.jpg')  # Save the plot to a file

