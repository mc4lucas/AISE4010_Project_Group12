import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def read_data(log):
    # Global Vars
    global traffic_Flow, traffic_occupancy, traffic_speed, traffic_Master_Dataframe


    # region Load Data
    data = np.load("PEMS08.npz") # Load raw data from file.
    traffic_Master_Array = data['data'] # Convert to a dataframe using pandas.
    log("Data has been Loaded!")
    print(traffic_Master_Array[0][0])

    ## Data has 17'856 time steps, with 170 locations and 3 features (flow, occupancy, speed) for each location.
    

    # Formatting the data into separate dataframes for flow, occupancy, and speed.

    traffic_Flow = pd.DataFrame(
        traffic_Master_Array[:,:,0],
        columns=[f"Sensor_{i+1}" for i in range(170)], # setting the column name.
        ) # Extract flow data from master array
    traffic_Flow.index=range(0, traffic_Flow.shape[0]) # Set index to represent time in 5-minute intervals.
    traffic_Flow.index.name = 'Time_Stamp' # setting the index name.


    traffic_occupancy = pd.DataFrame(
        traffic_Master_Array[:,:,1],
        columns=[f"Sensor_{i+1}" for i in range(170)],
        ) # Extract occupancy data from master array.
    traffic_occupancy.index=range(0, traffic_occupancy.shape[0])
    traffic_occupancy.index.name = 'Time_Stamp'


    traffic_speed = pd.DataFrame(
        traffic_Master_Array[:,:,2],
        columns=[f"Sensor_{i+1}" for i in range(170)],
        ) # Extract speed data from master array.
    traffic_speed.index=range(0, traffic_speed.shape[0])
    traffic_speed.index.name = 'Time_Stamp'

    # Make the master dataframe for all the data, with a multi-index for the features.
    traffic_Master_Dataframe = pd.concat(
        [traffic_Flow, traffic_occupancy, traffic_speed],
        axis=1,
        keys=['Flow', 'Occupancy', 'Speed']
    )

    # endregion

# Function to print the head of the selected sensor's data to the output box in the GUI.
def print_Head(sensor, log):

    selected_df = pd.DataFrame({
        "Flow": traffic_Flow.iloc[:, sensor], # all rows (time steps) for the selected sensor (column)
        "Occupancy": traffic_occupancy.iloc[:, sensor] * 100,
        "Speed": traffic_speed.iloc[:, sensor]
    })

    log(
        f"\nSensor {sensor+1} Data:\n\n"
        + selected_df.head().to_string()
    )

    # region Create the Exploratory Figures


    #Figure 1: Flow vs Time
    plt.figure(figsize=(10,6))
    plt.plot(traffic_Flow.index, traffic_Flow.iloc[:, sensor])
    plt.title(f"Traffic Flow - Sensor {sensor+1}")
    plt.xlabel("Time [5-minute intervals]")
    plt.ylabel("Vehicles")
    plt.show

    #Figure 2: Speed vs Occupancy
    plt.figure(figsize=(10,6))
    
    x = traffic_occupancy.iloc[:, sensor] * 100 # Extract occupancy data for the selected sensor and convert to percentage [all rows, column for the selected sensor]
    y = traffic_speed.iloc[:, sensor] # Extract speed data for the selected sensor [all rows, column for the selected sensor]
    z = np.polyfit(x, y, 2) # Fit a polynomial curve of degree 2

    p = np.poly1d(z) # Create a polynomial function from the coefficients [This will allow it to calculate the y values for any given x value based on the fitted polynomial curve]
    x_line = np.linspace(x.min(), x.max(), 500) # Using the polynomial function, generate 500 x values between the minimum and maximum occupancy values for the selected sensor. This will be used to plot the fitted polynomial curve.
    
    plt.scatter(x, y, alpha=0.3)

    plt.plot( # Drawing the line
        x_line, # x coordinates for the line
        p(x_line), # calculate the y coordinates for the line using the polynomial function
        color='green',
        linewidth=3,
        label='Polynomial Trend'
    )

    # Set the x and y limits to start from 0, so that the graph is easier to read and interpret.
    plt.xlim(left=0)
    plt.ylim(bottom=0)

    plt.xlabel("Occupancy (%)")
    plt.ylabel("Speed [MPH]")
    plt.title(f"Speed vs Occupancy - Sensor {sensor+1}")
    plt.legend()
    plt.show()

    # Generate some statistics for the selected sensor's data and print them to the output box in the GUI.
    log(f"\nSummary Statistics for Sensor {sensor+1}:\n\n" + selected_df.describe().to_string())

    # endregion
