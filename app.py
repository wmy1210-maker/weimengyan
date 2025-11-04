import random
import math
import numpy as np
import matplotlib.pyplot as plt

def random_palette(k=10):
    return [(random.uniform(0.6, 1), random.uniform(0.6, 1), random.uniform(0.6, 1)) for _ in range(k)]

def blob(center=(0.5, 0.5), r=0.3, points=100, wobble=0.15):
    angles = np.linspace(0, 2*math.pi, points)
    radii = r * (1 + wobble*(np.random.rand(points)-0.5))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y

if __name__ == "__main__":
    random.seed()
    plt.figure(figsize=(8, 8), dpi=300)
    plt.axis('off')
    plt.gca().set_facecolor((0.1, 0.1, 0.1))

    palette = random_palette(20)

    n_layers = 50
    for i in range(n_layers):
        cx, cy = random.random(), random.random()
        rr = random.uniform(0.05, 0.15)
        x, y = blob(center=(cx, cy), r=rr, wobble=random.uniform(0.2, 0.5), points=50)
        color = random.choice(palette)
        alpha = random.uniform(0.5, 0.9)
        plt.fill(x, y, color=color, alpha=alpha, edgecolor=(0,0,0,0.1), linewidth=0.3)

    plt.text(0.05, 0.90, "Vibrant Mosaic", fontsize=18, weight='bold',
             color='white', transform=plt.gca().transAxes)
    plt.text(0.05, 0.86, "Variation 1", fontsize=12, color='white', transform=plt.gca().transAxes)

    plt.xlim(0,1)
    plt.ylim(0,1)
    plt.show()
