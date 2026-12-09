import matplotlib.pyplot as plt
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
study = [3,4,3,4,3,5,4]
school = [7,7,7,7,7,0,0]
sleep = [8,8,8,7,8,9,9]
leisure = [6,5,6,6,6,10,11]
plt.stackplot(
    days, study, school, sleep, leisure, labels = ["Study", "School", "Sleep", "Leisure"]
)
plt.plot([],[], label = "Study")
plt.plot([],[], label = "School")
plt.plot([],[], label = "Sleep")
plt.plot([],[], label = "Leisure")
plt.title("Study vs Leisure Time Over a Weel")
plt.xlabel("Days")
plt.ylabel("Hours")
plt.legend()
plt.show()
total_study = sum(study)
total_school = sum(school)
total_sleep = sum(sleep)
total_leisure = sum(leisure)
activity_totals = {
    "Study": total_study,
    "School": total_school,
    "Sleep": total_sleep,
    "Leisure": total_leisure,
}
maximum_activity = max(activity_totals, keys = activity_totals.get)
print("Weekly Activity Hours:")
print("Study:", total_study)
print("School:", total_school)
print("Sheep:", total_sleep)
print("Leisure:", total_leisure)
print("\nAcitivity that consumes the maximum time:")
print(maximum_activity)