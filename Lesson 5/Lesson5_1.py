import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,15,7,20,18]
plt.plot(x,y)
plt.show()

import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100,120,140,130,170]
plt.plot(months, sales)
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [5,10,15,20,25]
plt.plot(x,y,color="red")
plt.show()

import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [2,4,6,8,10]
plt.plot(x,y, linestyle = "--")
plt.show()

import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [8,10,15,18,25]
plt.plot(x,y,color = "green", mmaker = "o", linewidth = 3, markersize = 8)
plt.show()

import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [12,15,18,16,20]
plt.plot[x,y]
plt.grid()
plt.show()

import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [20,30,25,35,40]
plt.plot(x,y)
plt.axis([0,6,0,50])
plt.show()

import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y= [10,20,30,40,50]
plt.plot(x,y)
plt.xlim(0,6)
plt.ylim(0.60)
plt.show()

import matplotlib.pyplot as plt
months = [1,2,3,4,5]
sales= [100,120,140,160,180]
plt.plot(months, sales, label = "Sales")
plt.legend()
plt.show()

import matplotlib.pyplot as plt
months = [1,2,3,4,5]
sales = [100,120,150,170,200]
profit = [20,25,35,40,55]
plt.plot(months, sales, label = "Sales")
plt.plot(months, profit, label = "Profit")
plt.legend()
plt.show()

import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
temperature = [18,22,28,35,40]
plt.plot(months, temperature, marker = "o", color = "orange")
plt.title("Monthly Temperature")
plt.xlabel("Months")
plt.ylabel("Temperature")
plt.grid()
plt.show()

import matplotlib.pyplot as plt
subjects = ["MAth", "Sceince", "English", "Computer", "History"]
marks = [92,85,95,98,88]
plt.plot(subjects,marks, marker = "*", color = "blue")
plt.title("Student Marks")
plt.show()

import matplotlib.pyplot as plt
x = []
y = []
for i in range(-5,6):
    x.append(i)
    y.append(2*i + 1)
plt.plot(x,y)
plt.grid()
plt.show()

import matplotlib.pyplot as plt
x = []
y = []
for i in range(-10, 11):
    x.append(i)
    y.append(i*i)
plt.plot(x,y)
plt.grid()
plt.show()

import numpy as np
import matplotlib.pyplot as plt
x = np.arange(-10, 10, 0.1)
y = x**2

plt.plot(x,y)
plt.grid()
plt.show()

import matplotlib.pyplot as plt
students = ["Ali", "Sara", "John", "Emma"]
marks = [80,92,75,88]
plt.bar(students, marks)
plt.show()
