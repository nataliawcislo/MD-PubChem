# main.py
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import PillowWriter

# =========================
# PARAMETRY
# =========================
BOX = 10.0
N_PARTICLES = 20
STEPS = 500

# =========================
# INICJALIZACJA POZYCJI I PREDKOSCI
# =========================
pos = np.random.rand(N_PARTICLES, 2) * BOX
vel = (np.random.rand(N_PARTICLES, 2) - 0.5) * 0.5
vel *= 0.1

# =========================
# FUNKCJE MD
# =========================
def compute_energy(pos, vel):
    # prosta energia: kinetic + harmonic pair potential
    E_kin = 0.5 * np.sum(vel**2)
    E_pot = 0
    for i in range(len(pos)):
        for j in range(i+1, len(pos)):
            r = np.linalg.norm(pos[i]-pos[j])
            E_pot += 0.5 * (r - 1.0)**2  # harmonic potential
    return E_kin + E_pot

def step(pos, vel, dt=0.05):
    # prosta integracja Euler
    acc = np.zeros_like(pos)
    for i in range(len(pos)):
        for j in range(len(pos)):
            if i==j:
                continue
            r_vec = pos[j]-pos[i]
            r = np.linalg.norm(r_vec)
            acc[i] += (r - 1.0) * r_vec / (r+1e-6)
    vel += acc*dt
    pos += vel*dt
    pos = pos % BOX
    return pos, vel

# =========================
# DANE STATYSTYCZNE
# =========================
E_list = []
norm_list = []
T_list = []
msd_list = []
pos0 = pos.copy()

# =========================
# ANIMACJA
# =========================
fig, ax = plt.subplots()
sc = ax.scatter(pos[:,0], pos[:,1], s=20)
ax.set_xlim(0, BOX)
ax.set_ylim(0, BOX)

def update(frame):
    global pos, vel
    pos, vel = step(pos, vel)
    E = compute_energy(pos, vel)
    E_list.append(E)
    T = np.mean(vel**2)
    norm = np.linalg.norm(pos)
    msd = np.mean((pos - pos0)**2)
    
    norm_list.append(norm)
    T_list.append(T)
    msd_list.append(msd)

    sc.set_offsets(pos)
    ax.set_title(f"E={E:.2f} T={T:.2f} MSD={msd:.2f}")
    return sc,

ani = animation.FuncAnimation(fig, update, frames=STEPS, interval=50)
writer = PillowWriter(fps=20)
ani.save("md_simulation.gif", writer=writer)
plt.show()

# =========================
# PLOT STATYSTYCZNY
# =========================
plt.figure()
plt.plot(E_list)
plt.title("Energy vs time")
plt.xlabel("Step")
plt.ylabel("Energy")
plt.show()

plt.figure()
plt.plot(norm_list)
plt.title("Hilbert norm ||x(t)|| vs time")
plt.xlabel("Step")
plt.ylabel("||x(t)||")
plt.show()

plt.figure()
plt.plot(T_list)
plt.title("Temperature proxy vs time")
plt.xlabel("Step")
plt.ylabel("T")
plt.show()

plt.figure()
plt.plot(msd_list)
plt.title("Mean squared displacement (MSD)")
plt.xlabel("Step")
plt.ylabel("MSD")
plt.show()

# =========================
# HISTOGRAM ODLEGŁOŚCI
# =========================
distances = []
for i in range(N_PARTICLES):
    for j in range(i+1, N_PARTICLES):
        distances.append(np.linalg.norm(pos[i]-pos[j]))
plt.figure()
plt.hist(distances, bins=15)
plt.title("Histogram of pairwise distances")
plt.show()