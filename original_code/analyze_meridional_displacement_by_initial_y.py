# -*- coding: utf-8 -*-
"""
Created on Sat Jan  8 11:08:05 2022

@author: Anika Nath
"""

# Purpose: Investigate how far particles move north or south before reaching
# within 1 km of the ice shell, grouping them by their initial north-south
# position.
import matplotlib.pyplot as plt
import netCDF4 as nc
from matplotlib import animation
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from itertools import count
from math import pi
import numpy as np
#% matplotlib qt

Omega_Europa = 2.1e-5  # Rotation rate [1/rad]
rotation_period_Europa = 2*pi / Omega_Europa  # [s]

f = './Particle 0 y-position vs. z-position.gif'
fn = './icy_moon_long_channel_particles.nc'
ds = nc.Dataset(fn)

particle_id = ds['particle_id'][:]
num_particles = len(particle_id)

def transit_time(particle_num, threshold_z=-1000):
    z = ds['z'][:, particle_num]
    
    return ds['time'][np.argmax(z > threshold_z)]
'''
    for i in range(len(z)):
        if z[i] > threshold_z:
            return ds['time'][i]
    return None
'''

'''
def compute_transit_times(ds, threshold_z=-100):
    z = ds['z'][:, :]
    y_array = ds['y'][:, :]
    y_initial = ds['y'][0, :]
    max_y = max(y_initial)
    min_y = min(y_initial)
    group_interval = (max_y - min_y)/3
    num_groups = (max_y - min_y)/group_interval
    7 3 9 4 2 11 0 y-value to split - sample data
    group_interval=4
    num_groups=
    should be 0 2 3 group 1   4 7 groupp 2    9 11 group 3
    
    use to ffigure algorithm
    y_displacement = []
    for i in range(num_particles):
        y_displacement.append(y_array[i, num_particles] - y_array[i, 0])
    print(np.shape(y))
    print(y)
    
    threshold_indices = np.argmax(z > threshold_z, axis=0)
    transit_times = y_displacement[threshold_indices]
    return transit_times
'''

def compute_y_displacement(ds, threshold_z=-1000):
    y = ds['y'][:, :]
    z = ds['z'][:, :]
    
    threshold_indices = np.argmax(z > threshold_z, axis=0)
    
    n_particles = y.shape[1]
    y_final = np.array([y[threshold_indices[n], n] for n in range(n_particles)])
    y_initial = y[0, :]
    return y_final - y_initial

def compute_y_displacement_with_y_bounds(ds, y_min, y_max, threshold_z=-1000):
    y = ds['y'][:, :]
    z = ds['z'][:, :]
    y_initial = ds['y'][0, :]
    
    indices_to_keep = (y_min <= y_initial) & (y_initial <= y_max)
    
    z = z[:, indices_to_keep]
    y = y[:, indices_to_keep]
    y_initial = y_initial[indices_to_keep]
    
    threshold_indices = np.argmax(z > threshold_z, axis=0)
    n_particles = y.shape[1]
    y_final = np.array([y[threshold_indices[n], n] for n in range(n_particles)])
    return y_final - y_initial
 
# transit_times = [float(transit_time(n)) for n in range(60)]
y_displacement = compute_y_displacement(ds)
#transit_times_in_rp = transit_times / rotation_period_Europa

plt.hist(y_displacement, bins=50, density=True)
plt.xlabel("delta y (m)")
plt.ylabel("Probability density")
#plt.savefig("delta_y_probability_distribution.png", dpi=300)

delta_y400 = compute_y_displacement_with_y_bounds(ds, -400000, -200000)
plt.hist(delta_y400 / 1000, bins=20)

delta_y50 = compute_y_displacement_with_y_bounds(ds, -50000, 50000)
plt.hist(delta_y50 / 1000, bins=20)
i=400000
interval=100
km=1000
y_min = int(min(ds['y'][0, :]))
y_max = int(max(ds['y'][0, :]))

y_displacement_middle = compute_y_displacement_with_y_bounds(ds, i, i + interval * km)
plt.hist(y_displacement_middle, density=True, histtype='step')
#plt.rc('ytick', labelsize=8) 
km = 1000
interval = 300
y_min = int(min(ds['y'][0, :]))
y_max = int(max(ds['y'][0, :]))
print(y_min, y_max)

plt.rcParams.update({'font.size': 10})

for i, j in zip(range(-400000, 400000, interval * km), range(100, 330, 100)):
    if j == 200:
        interval = 200
    y_displacement_middle = compute_y_displacement_with_y_bounds(ds, i, i + interval * km)
    '''if j >= 301:
        plt.subplot("%i" % (j + 10))
    else:
        plt.subplot("%i" % j)'''
    plt.subplot(311)
    plt.hist(y_displacement_middle/km, bins=75, density=True, label="%i km to %i km" % (i/km, i/km + interval), histtype='step')
    #plt.rc('ytick', labelsize=8) 
    plt.title("Meridional Displacement for Original Simulation", fontsize=15, y=1.2)
    plt.xlabel("Delta y (km)", fontsize=13)
    plt.ylabel("Probability Density", fontsize=13)
    plt.legend()
    plt.savefig("Meridional Displacement -400 km to 400 km Original Simulation.png", bbox_inches="tight")
    #plt.savefig("testing_transit_times%i.png" %i, dpi=300)
    