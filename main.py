import platform
import time
import pandas as pd
import plotly.express as px
import numpy as np
import subprocess
import re
import statistics

def get_wifi_signal_strength() -> int:
    """Get the signal strength of the wifi connection.
    
    Returns:
        The signal strength in dBm.
    """
    # Question 1: What is dBm? What values are considered good and bad for WiFi signal strength?
    # dBm is a unit of measurement for power levels, especially for RF signals. -50 dBm to -67 dBm 
    # is usually considered good, while below -90 dBm is bad.

    # Question 2: Why do we need to check the OS? What is the difference between the commands for each OS?
    # We need to check the OS because different OSes have different commands to check the output and thus require different
    # command calls and output processing. While Linux and macOS output the dBm directly, Windows outputs the signal as a 
    # percentage, requiring processing in order to convert into dBm. However, compared to Linux, macOS requires a different regex
    # because it is formatted differently.

    # Question 3: In your own words, what is subprocess.check_output doing? What does it return?
    # HINT: https://docs.python.org/3/library/subprocess.html#subprocess.check_output
    # This method runs a given command line command and returns its output. We have specified that we run the command within a shell. 

    # Question 4: In your own words, what is re.search doing? What does it return?
    # HINT: https://docs.python.org/3/library/re.html#re.search
    # This method scans through a given string and looks for the specified regex pattern until a match is found. It returns the
    # first match found, and None if no match is found. In our calling of re.search we also specify that we should decode the output
    # from utf-8. 

    # Question 5: In the Windows case, why do we need to convert the signal quality to dBm?
    # We need to convert the signal quality to dBm because it is originally given as a percentage (signal_quality), rather than dBm.
    # Our experiment measures signal strength in dBm. 

    # HINT: https://learn.microsoft.com/en-us/windows/win32/api/wlanapi/ns-wlanapi-wlan_association_attributes?redirectedfrom=MSDN
    if platform.system() == 'Linux': # Linux
        output = subprocess.check_output("iwconfig wlan0", shell=True)
        match = re.search(r"Signal level=(-?\d+) dBm", output.decode('utf-8'))
        signal_strength = int(match.group(1))
    elif platform.system() == 'Windows': # Windows
        output = subprocess.check_output("netsh wlan show interfaces", shell=True)
        match = re.search(r"Signal\s*:\s*(\d+)%", output.decode('utf-8'))
        signal_quality = int(match.group(1))
        signal_strength = -100 + signal_quality / 2
    elif platform.system() == 'Darwin': # Mac
        output = subprocess.check_output("sudo wdutil info", shell=True, stderr=subprocess.STDOUT)
        # The new regex looks for "RSSI" (Received Signal Strength Indicator).
        match = re.search(r"RSSI\s+:\s*(-?\d+)", output.decode('utf-8', errors='ignore'))        
        signal_strength = int(match.group(1))
        print(signal_strength)
    else:
        raise Exception("Unknown OS")

    return signal_strength

def main():
    # Choose at least 5 locations to sample the signal strength at
    # These can be rooms in your house, hallways, different floors, outside, etc. (as long as you can get a WiFi signal)
    locations = ['bedroom', 'living room', 'kitchen', 'bathroom', 'hallway']
    samples_per_location = 10 # number of samples to take per location
    time_between_samples = 1 # time between samples (in seconds)

    data = [] # list of data points
    for location in locations:
        print(f"Go to the {location} and press enter to start sampling")
        input() # wait for the user to press enter
        signal_strengths = [] # list of signal strengths at this location

        # TODO: collect 10 samples of the signal strength at this location, waiting 1 second between each sample
        # HINT: use the get_wifi_signal_strength function
        for i in range(10):
            signal_strengths.append(get_wifi_signal_strength())
        
        # TODO: calculate the mean and standard deviation of the signal strengths you collected at this location
        signal_strength_mean = (sum(signal_strengths) * 1.0) / len(signal_strengths)
        signal_strength_std = statistics.stdev(signal_strengths)

        # Question 6: What is the standard deviation? Why is it useful to calculate it?
        # The standard deviation measures the average amount of variability in the dataset compared to the mean. 
        # It is useful to calculate because it shows how variable the dataset, and thus how uncertain the data is. 
        # If the dataset was incredibly variable, that means the results of each trial were not able to be reproduced,
        # indicating high uncertainity and thus a possible issue with the experiment.

        data.append((location, signal_strength_mean, signal_strength_std))

    # create a dataframe from the data
    df = pd.DataFrame(data, columns=['location', 'signal_strength_mean', 'signal_strength_std'])

    # Question 7: What is a dataframe? Why is it useful to use a dataframe to store the data?
    # HINT: https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html
    # HINT: print the dataframe to see what it looks like
    # print(df)
    # A dataframe is essentially a 2D array. It's useful to use a dataframe because it allows you to capture relationships
    # within the data given its two-dimensionality. For example, you could use a dataframe to represent an adjacency matrix,
    # where each column and row represents a specific node, and the intersection of a column and row that is marked as 1 represents
    # adjacent nodes. In this case, the df is useful because we can group the data of multiple trials together (where each row is a trial),
    # allowing us to process the data row by row via for loop instead of having to process each location manually.

    # TODO: plot the data as a bar chart using plotly
    # HINT: https://plotly.com/python/bar-charts/
    # NOTE: use the error_y parameter of px.bar to plot the error bars (1 standard deviation)
    #   documentation: https://plotly.com/python-api-reference/generated/plotly.express.bar.html
    fig = px.bar(df, 
                x='location', 
                y='signal_strength_mean', 
                error_y='signal_strength_std', 
                title='Average WiFi Signal Strength by Location',
                labels={'signal_strength_mean': 'Signal Strength (dBm)', 'location': 'Location'}
    )
    # Question 8: Why is it important to plot the error bars? What do they tell us?
    # It's important to plot the error bars because they tell us the variability and thus uncertainty of the data point.
    # A longer error bar indicates greater variability/uncertainity, while a shorter one indicates the opposite. 
    # Thus, if an error bar is unusually longer for a certain location, it indicates that perhaps something was interferring 
    # with the experiment at that location. 

    # write the plot to a file - make sure to commit the PNG file to your repository along with your code
    fig.write_image("signal_strength.png")

    # Question 9: What did you observe from the plot? How does the signal strength change as you move between locations?
    #             Why do you think signal strength is weaker in certain locations?
    # The signal strength was the best (~-30 dBm) in the living room, which makes sense because at that point I was directly next to my hotspot. 
    # It was the worst in the hallway, which makes sense because I walked all the way down the hallway and was the farthest from my hotspot
    # at that point. The error bars were also relatively small, except for the bathroom, which displayed a bit more variability. 
    # In general, the signal strength was stronger closer the the router/hotspot, and weaker farther from it. The signal strength is weaker in 
    # certain locations because those locations are farther, and often there are more physical objects (door, wall, etc) for the signal
    # to go through. 


if __name__ == "__main__":
    main()
