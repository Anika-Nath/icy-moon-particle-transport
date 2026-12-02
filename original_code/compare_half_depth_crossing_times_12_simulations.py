# -*- coding: utf-8 -*-
"""
Created on Sat Jan  8 11:08:05 2022
@author: Anika Nath
"""

# Purpose: Compare how long particles take to reach half the ocean depth
# across 12 simulations.
import numpy as np
import xarray as xr
import glob
import matplotlib.pyplot as plt

num_sim = 12
sim_order = [3, 5, 9, 2, 6, 8, 1, 4, 7, 10, 11, 12]
threshold_z_arr = -1000*np.array([10,10,10,30,30,30,60,60,60,60,60,60])/2
#threshold_z = -1000
#threshold_z = -1000 * 60
fig, ax = plt.subplots(4,3, figsize=(22, 22))

for i in range(1, num_sim + 1):
    sim = sim_order[i - 1]
    threshold_z = threshold_z_arr[sim - 1]

    fn = glob.glob(f"./run*/icy_moon_long_channel_particles_sim{sim}.nc")
    
    ds = xr.open_mfdataset(fn, decode_times=False)
    
    Omega_Enceladus = ds.attrs['rotation_rate']  # Rotation rate [1/rad]
    rotation_period_Enceladus = 2*np.pi / Omega_Enceladus # [s]
    
    particles = ds.particle_id.values
    time = ds.time.values
    
    z = ds.z.values
    is_z_gt_threshold = (z > threshold_z)
    particles_cross_threshold = np.any(is_z_gt_threshold, axis=0)
    
    z_particles_that_cross_threshold = z[:, particles_cross_threshold]
    
    time_particles_cross_threshold = np.argmax(z_particles_that_cross_threshold > threshold_z, axis=0)
    
    particles = particles[particles_cross_threshold]
    times = time[time_particles_cross_threshold]/rotation_period_Enceladus
    print(times)
    
    ax[(i - 1)//3][i%3 - 1].hist(times)
    ax[(i - 1)//3][i%3 - 1].set_title(f'Transit Times for Simulation {i}')
    ax[(i - 1)//3][i%3 - 1].set_xlabel('Transit time (rot. periods)')
    ax[(i - 1)//3][i%3 - 1].set_ylabel('Number of particles')
fig.savefig('transit_hist_0.5H.png', bbox_inches='tight', dpi=150)