# EE 250 Lab 5

## Team Members
- Rida Faraz
- Leyaa George

## Lab Question Answers
**Question 1: What is dBm? What values are considered good and bad for WiFi signal strength?**
dBm is a unit of measurement for power levels, especially for RF signals. -50 dBm to -67 dBm is usually considered good, while below -90 dBm is bad.

**Question 2: Why do we need to check the OS? What is the difference between the commands for each OS?**
We need to check the OS because different OSes have different commands to check the output and thus require different command calls and output processing. While Linux and macOS output the dBm directly, Windows outputs the signal as a percentage, requiring processing in order to convert into dBm. However, compared to Linux, macOS requires a different regex because it is formatted differently.

**Question 3: In your own words, what is subprocess.check_output doing? What does it return?**

**Question 4: In your own words, what is re.search doing? What does it return?**

**Question 5: In the Windows case, why do we need to convert the signal quality to dBm?**
We need to convert the signal quality to dBm because it is originally given as a percentage (signal_quality), rather than dBm. Our experiment measures signal strength in dBm. 

**Question 6: What is the standard deviation? Why is it useful to calculate it?**
The standard deviation measures the average amount of variability in the dataset compared to the mean. It is useful to calculate because it shows how variable the dataset, and thus how uncertain the data is.  If the dataset was incredibly variable, that means the results of each trial were not able to be reproduced, indicating high uncertainity and thus a possible issue with the experiment.

**Question 7: What is a dataframe? Why is it useful to use a dataframe to store the data?**
A dataframe is essentially a 2D array. It's useful to use a dataframe because it allows you to capture relationships within the data given its two-dimensionality. For example, you could use a dataframe to represent an adjacency matrix, where each column and row represents a specific node, and the intersection of a column and row that is marked as 1 represents adjacent nodes. In this case, the df is useful because we can group the data of multiple trials together (where each row is a trial), allowing us to process the data row by row via for loop instead of having to process each location manually.

**Question 8: Why is it important to plot the error bars? What do they tell us?**
It's important to plot the error bars because they tell us the variability and thus uncertainty of the data point. A longer error bar indicates greater variability/uncertainity, while a shorter one indicates the opposite. Thus, if an error bar is unusually longer for a certain location, it indicates that perhaps something was interferring  with the experiment at that location. 

**Question 9: What did you observe from the plot? How does the signal strength change as you move between locations? Why do you think signal strength is weaker in certain locations?**
