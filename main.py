import matplotlib.pyplot as plt
import numpy as np

months = ["July","August","September","October","November"]
traffic_sources = ["Searches","Direct","Social media"]
visitors = [50,39,70],[53,47,80],[59,42,90],[56,51,87],[62,51,92]
visitors_by_source = list(zip(*visitors))

x = np.arange(len(months))
width = 0.2
fig,ax = plt.subplots(figsize=(8,5))

for i,source in enumerate(traffic_sources):
    ax.bar(x + i*width,visitors_by_source[i],width,edgecolor='black',label=source)

ax.set_xlabel("Months")
ax.set_ylabel("Number of visitors(1000)")
ax.set_title("Visitors by Traffic source")
ax.set_xticks(x + width/2)
ax.set_xticklabels(months)
ax.legend()

plt.show()

