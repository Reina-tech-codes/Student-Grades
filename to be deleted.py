# This program calculates the average steps taken per day over a week, checks if the daily step goal was met, and provides a performance summary.
def average(total, days):
    return total / days


def goals_met(steps, goal):
    return steps >= goal


def performance_summary(weekly_steps, calories, minutes):
    print('Performance Summary:')
    print(
        f"Steps: {weekly_steps}, Calories Burned: {calories}, Active Minutes: {minutes}")


weekly_steps = int(input("Enter the total number of steps taken this week: "))
calories = float(input("Enter the number of calories burned: "))
minutes = int(input("Enter the number of active minutes: "))
goal = int(input("Enter your daily steps goal: "))
days = 7
avg_steps = average(weekly_steps, days)

performance_summary(weekly_steps, calories, minutes)
print(f"Average Steps per Day: {avg_steps}")
print(f"Goal Met: {'Yes' if goals_met(avg_steps, goal) else 'No'}")
