#Amogh Keskar
#Visual Studio Code
#Tools used: Python 3.15.3, NumPy 1.26.2, Matplotlib 3.8.2

import numpy as np
import matplotlib.pyplot as plt

#Variable Definitions:
# P = Load on beam (N)
# L = Length of beam (m)
# a = fixed position where the load sits from the left (m)
# R_A = Reaction about point A (N)
# R_B = Reaction about point B (N)

#Case 1: Simply supported beam with a point load at a distance 'a' from the left support

# This function gives the reactions about Point A and Point B, respectively
def reactions(L, P, a):
    if L <= 0:
        raise ValueError("Beam length must be positive.")
    if not (0 <= a <= L):
        raise ValueError("Load must be on the beam")
    R_B = P * a / L
    R_A = P - R_B
    return R_A, R_B

# New Variables:
# x = distance along the beam from the left (m)
# V = Shear (N)
# M = Moment (N*m)

# This function gives position x, shear V, and bending moment M along the beam
def shear_and_moment(L, P, a, n = 1001):
    R_A = reactions(L, P, a)
    x = np.sort(np.append(np.linspace(0, L, n), a))
    V = np.where(x < a, R_A, R_A - P)
    M = np.where(x < a, R_A * x, R_A * x - P * (x - a))
    return x, V, M

# This function plots the shear and moment diagram on a graph, allowing graphical analysis
def plot(x, V, M):
    fig, (top, bottom) = plt.subplots(2, 1, sharex=True)
    for ax, y, label in ((top, V, "Shear V (N)"), (bottom, M, "Moment M (N*m)")):
        ax.plot(x, y)
        ax.fill_between(x, y, alpha=0.2)
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_ylabel(label)
    top.set_title("Shear and Moment Diagrams")
    bottom.set_xlabel("Position x (m)")
    starts = np.flatnonzero(np.r_[True, np.diff(V) != 0])
    ends = np.r_[starts[1:], len(V)] - 1
    for i, j in zip(starts, ends):
        middle = (x[i] + x[j]) / 2
        top.annotate(f"{V[i]:.1f} N", (middle, V[i]), ha="center", va="bottom")
    top.margins(y=0.2)
    for i in starts[1:]:
        bottom.annotate(f"{M[i]:.1f} N·m", (x[i], M[i]), ha="center", va="bottom")
    bottom.margins(x=0.08, y=0.2)
    fig.tight_layout()
    plt.show()

# This function exists in the case that there are multiple P values (multiple loads)
def multi_load(L, loads, n=1001):
    positions = [a for P, a in loads]
    x = np.sort(np.append(np.linspace(0, L, n), positions))
    V = np.zeros_like(x)
    M = np.zeros_like(x)
    for P, a in loads:
        R_A, _ = reactions(L, P, a)
        V += np.where(x < a, R_A, R_A - P)
        M += np.where(x < a, R_A * x, R_A * x - P * (x - a))
    return x, V, M

# Counting the amount of loads the beam experiences
def get_inputs():
    L = float(input("Beam length (m): "))
    count = int(input("How many point loads? "))
    loads = []
    for i in range(count):
        P = float(input(f"Load {i + 1} size (N): "))
        a = float(input(f"Load {i + 1} distance from left (m): "))
        loads.append((P, a))
    return L, loads

if __name__ == "__main__":
    L, loads = get_inputs()
    x, V, M = multi_load(L, loads)
    print(f"Max moment = {M.max():.1f} N·m")
    plot(x, V, M)