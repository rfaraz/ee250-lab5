# EE 250 Lab 5

## Team Members
- Rida Faraz
- Leyaa George

## Part 1 Question Answers
**1. What is dBm? What values are considered good and bad for WiFi signal strength?**
dBm is a unit of measurement for power levels, especially for RF signals. -50 dBm to -67 dBm is usually considered good, while below -90 dBm is bad.

**2. Why do we need to check the OS? What is the difference between the commands for each OS?**
We need to check the OS because different OSes have different commands to check the output and thus require different command calls and output processing. While Linux and macOS output the dBm directly, Windows outputs the signal as a percentage, requiring processing in order to convert into dBm. However, compared to Linux, macOS requires a different regex because it is formatted differently.

**3. In your own words, what is subprocess.check_output doing? What does it return?**
This method runs a given command line command and returns its output. We have specified that we run the command within a shell.

**4. In your own words, what is re.search doing? What does it return?**
This method scans through a given string and looks for the specified regex pattern until a match is found. It returns the first match found, and None if no match is found. In our calling of re.search we also specify that we should decode the output from utf-8. 

**5. In the Windows case, why do we need to convert the signal quality to dBm?**
We need to convert the signal quality to dBm because it is originally given as a percentage (signal_quality), rather than dBm. Our experiment measures signal strength in dBm. 

**6. What is the standard deviation? Why is it useful to calculate it?**
The standard deviation measures the average amount of variability in the dataset compared to the mean. It is useful to calculate because it shows how variable the dataset, and thus how uncertain the data is.  If the dataset was incredibly variable, that means the results of each trial were not able to be reproduced, indicating high uncertainity and thus a possible issue with the experiment.

**7. What is a dataframe? Why is it useful to use a dataframe to store the data?**
A dataframe is essentially a 2D array. It's useful to use a dataframe because it allows you to capture relationships within the data given its two-dimensionality. For example, you could use a dataframe to represent an adjacency matrix, where each column and row represents a specific node, and the intersection of a column and row that is marked as 1 represents adjacent nodes. In this case, the df is useful because we can group the data of multiple trials together (where each row is a trial), allowing us to process the data row by row via for loop instead of having to process each location manually.

**8. Why is it important to plot the error bars? What do they tell us?**
It's important to plot the error bars because they tell us the variability and thus uncertainty of the data point. A longer error bar indicates greater variability/uncertainity, while a shorter one indicates the opposite. Thus, if an error bar is unusually longer for a certain location, it indicates that perhaps something was interferring  with the experiment at that location. 

**9. What did you observe from the plot? How does the signal strength change as you move between locations? Why do you think signal strength is weaker in certain locations?**
The signal strength was the best (~-30 dBm) in the living room, which makes sense because at that point I was directly next to my hotspot. It was the worst in the hallway, which makes sense because I walked all the way down the hallway and was the farthest from my hotspot at that point. The error bars were also relatively small, except for the bathroom, which displayed a bit more variability. In general, the signal strength was stronger closer the the router/hotspot, and weaker farther from it. The signal strength is weaker in certain locations because those locations are farther, and often there are more physical objects (door, wall, etc)
for the signal to go through. 

## Part 2 Question Answers
**1. How does distance affect TCP and UDP throughput?**
Distance affects TCP and UDP throughput by an inverse relation. The greater the distance, the lower the overall throughput. We can draw this conclusion by observing the data, and intuitively, the conclusion can be drawn realizing that the signal is weaker the greater the distance is. 

**2. At what distance does significant packet loss occur for UDP?**
Significant packet loss occurs at 5m for UDP. There was also a spike in packet loss at 2m, however that make have been because of physical obstacles also being in the way at that time, in addition to the distance. 

**3. Why does UDP experience more packet loss than TCP?**
UDP experiences greater packet loss than TCP because UDP does not provide congestion control. If a network is congested or a router is full, UDP is unable to detect that. It continuously sends data without checking the connection, meaning some of the packets may get loss if a connection isn't properly established or a network is full.

**4. What happens if we increase the UDP bandwidth (-b 100M)?**
If we increase UDP bandwidth by a smaller amount, the throughput increases. More packets are delivered successfully and the overall reliability increases. However, when we increase the UDP bandwidth by too large of an amount, the reliability begins to decrease once again. There is much higher packet loss, which likely occurs because the bandwidth exceeds the network's capacity. 

**5. Would performance be different on 5 GHz Wi-Fi vs. 2.4 GHz?**
Yes, there is a significant difference in performance between 5 GHz and 2.4 GHz wifi. The lower the frequency, the longer the wavelength. Speed wise, the 5 GHz wifi performs better, because the shorter distance results in less interference and quicker delivery. Less interference also means more reliability and lower packet loss. Distance wise, the 2.4 GHz wifi performs better, as the longer wavelength allows the signals to travel for a longer range. 
