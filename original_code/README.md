# Original Code: Particle Transport in Icy-Moon Oceans

These are five Python scripts from my 2022 UROP. I used them to visualize particle trajectories, calculate transit times and north–south displacements, and compare particle transport across simulations with different ocean conditions.

The simulation data were provided by the research group. Ali Ramadhan helped me develop a vectorized approach to calculating transit times, and John Marshall developed the theoretical scaling relationships used in the comparisons. 

The scripts require the original NetCDF simulation data (not included), NumPy, Matplotlib, netCDF4, xarray, and Pillow for the animation.

Only the file paths have been changed for public sharing. Some early scripts do not account for particles that never cross the specified depth threshold. Later transit-time scripts filter out these particles. See the main notebook for an explanation of the analysis.
