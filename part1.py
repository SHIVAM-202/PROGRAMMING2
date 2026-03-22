# Shivam patel - 25114960
import csv

def main():
    student_id = "25114960"
    target_member = student_id[-1] 
    
    with open("workoutTracker.csv", "r") as file:
    # skipinitialspace=True to handle spaces after commas
        reader = csv.DictReader(file, skipinitialspace=True)

        for row in reader:
            if row["MemberNumber"] == target_member:
                print(f"Member {row['MemberNumber']} Workout Summary:")
                print(f"  Total Workouts:    {row['TotalWorkouts']}")
                print(f"  Calories Burned:   {row['CaloriesBurned']}")
                print(f"  Avg Heart Rate:    {row['AvgHeartRate']} bpm")
                print(f"  Distance:          {row['DistanceKm']} km")
                print(f"  Workout Duration:  {row['WorkoutDuration']} min")
                print(f"  Personal Bests:    {row['PersonalBests']}")
                print(f"  Sessions Attended: {row['SessionsAttended']}")
                return


        print(f"Member {target_member} not found.")

if __name__ == "__main__":
    main()