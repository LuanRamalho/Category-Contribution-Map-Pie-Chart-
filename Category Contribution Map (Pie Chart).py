import matplotlib.pyplot as plt

categories = ["AI", "Web", "Data", "Cloud"]
values = [26, 31, 25, 22]

plt.pie(values, labels=categories, autopct="%.0f%%")

plt.title("Technology Contribution")
plt.show()