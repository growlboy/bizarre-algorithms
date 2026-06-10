# Inspired by Roughgarden

# Install "pip install matplotlib"

import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math

def merge(m1, m2, index):
    l1 = len(m1)
    l2 = len(m2)

    i = 0
    j = 0
    newm = []
    while i < l1 and j < l2:
        if m1[i][index] > m2[j][index]:
            newm.append(m2[j])
            j+=1
        else:
            newm.append(m1[i])
            i+=1
        
    if j < l2:
        newm += m2[j:l2]
    else:
        newm += m1[i:l1]
        
    return newm

def mergesort(m, index):
    if len(m) == 1:
        return m
    elif len(m) == 2:
        if m[0][index] > m[1][index]:
            temp = m[0]
            m[0] = m[1]
            m[1] = temp
        return m
    else:
        m1 = mergesort(m[0:len(m)//2], index)
        m2 = mergesort(m[len(m)//2:len(m)], index)
        
        return merge(m1, m2, index)


def graphic(xy, p1, p2):
    root = tk.Tk()
    root.title("Closest pair graphic")
    root.geometry("500x400")

    x_data = []
    y_data = []

    for i in xy:
        x_data.append(i[0])
        y_data.append(i[1])


    fig = Figure(figsize=(5, 4), dpi=100)
    ax = fig.add_subplot(111)

    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

    ax.clear()
    
    ax.scatter(x_data, y_data, marker='o', color='b', label='all')
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], marker='o', color='r', label='shortest distance')
    ax.set_title("Points data")
    ax.grid(True)
    ax.legend()
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    
    canvas.draw()

    root.mainloop()

def distance(p1, p2):
    min_dist = float('inf')
    if p1 == None or p2 == None:
        return min_dist
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def closest_pair_XY(Px, Py):
    l = len(Px)

    if l <= 3:
        min_dist = float('inf')
        p1, p2 = None, None
        for i in range(l):
            for j in range(i + 1, l):
                dist = distance(Px[i], Px[j])
                if dist < min_dist:
                    min_dist = dist
                    p1, p2 = Px[i], Px[j]

        return p1, p2
    
    mid = l // 2
    midp = Px[mid]

    Px1 = Px[0:len(Px)//2]
    Px2 = Px[len(Px)//2:len(Px)]
 
    Lx = Px1
    Ly = [p for p in Py if p[0] <= midp[0]]
    Rx = Px2
    Ry = [p for p in Py if p[0] > midp[0]]

    l1, l2 = closest_pair_XY(Lx, Ly)
    r1, r2 = closest_pair_XY(Rx, Ry)
    d = min(distance(l1, l2), distance(r1, r2))

    strip = []
    for p in Py:
        if abs(p[0] - midp[0]) < d:
            strip.append(p)

    strip_size = len(strip)
    p1, p2 = None, None
    for i in range(strip_size):
        for j in range(i + 1, min(i + 8, strip_size)):
            dist = distance(strip[i], strip[j])
            if dist < d:
                d = dist
                p1, p2 = strip[i], strip[j]

    minall = min(distance(l1, l2), distance(r1, r2), distance(p1, p2))
    if minall == distance(l1, l2):
        return (l1, l2)
    if minall == distance(r1, r2):
        return (r1, r2)
    if minall == distance(p1, p2):
        return (p1, p2)


def closest_pair(m):
    my = mergesort(m, 1)
    mx = mergesort(m, 0)
    return closest_pair_XY(mx, my)


B = [
        (10.5, 20.3), (85.1, 90.4), (45.0, 12.8), (63.2, 77.1),
        (5.0, 80.0),  (99.1, 2.3),  (33.4, 55.6), (71.8, 19.0),
        (50.0, 40.0)
] # Your data :)

p1, p2 = closest_pair(B)

print(p1, p2)

graphic(B, p1, p2)