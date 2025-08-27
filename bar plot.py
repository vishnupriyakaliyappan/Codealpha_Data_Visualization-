import matplotlib.pyplot as plt
labels=["tamil","english","maths","physics","chemistry","cs"]
usage=[79.8,67.3,77.8,68.4,70.2,88.5]
y_positions=range(len(labels))
plt.bar(y_positions,usage)
plt.xticks(y_positions,labels)
plt.show()
