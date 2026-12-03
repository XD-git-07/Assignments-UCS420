// Importing Required Libraries 

import pandas as pd
import numpy as np



data = {
    'Interval': [1, 2, 3, 4, 5, 6, 7, 8],
    'CPU Usage': [35, 42, 85, 90, 45, 50, 55, 83],
    'Status': ['Up', 'Up', 'Down', 'Down', 'Up', 'Up', 'Up', 'Down']
}




df = pd.DataFrame(data)

    print(df)

    // Calculating Mean and Standard Deviation


    mean_cpu = df['CPU Usage'].mean()
std_cpu = df['CPU Usage'].std()

      

    print("Mean CPU Usage:", mean_cpu)
     


print("Standard Deviation:", std_cpu)






   // Convert CPU Usage into a NumPy array

   

   cpu_array = np.array(df['CPU Usage'])

    above_mean = cpu_array[cpu_array > mean_cpu]

    print("CPU readings greater than mean:", above_mean)
   

print("Count:", len(above_mean))

// Identifying the higest CPU Usage




   max_index = df['CPU Usage'].idxmax()

   print("Highest CPU Usage:", df.loc[max_index, 'CPU Usage'])
  



print("Interval:", df.loc[max_index, 'Interval'])
  


    

print("Server Status:", df.loc[max_index, 'Status'])


// Using shift() to identify intervals

status_change = df['Status'] != df['Status'].shift()

changed_intervals = df.loc[status_change & (df.index != 0), 'Interval']





print("Intervals where status changes:", changed_intervals.tolist())


// Calculating the average CPU usage for each streak

    

    
    df['Streak_ID'] = (df['Status'] != df['Status'].shift()).cumsum()


                                     
                                     streak_avg = df.groupby('Streak_ID')['CPU Usage'].mean()


           
             print("Average CPU Usage for each streak:")

           
           
           print(streak_avg)

 
           
             highest_streak = streak_avg.idxmax()


                            
                            print("\nStreak with highest average CPU usage:", highest_streak)

                            
                            print("Highest Average CPU Usage:", streak_avg.max())
