# Particle Transport in Icy-Moon Oceans

MIT Department of Earth, Atmospheric and Planetary Sciences | UROP, 2022

Faculty Supervisor: John Marshall  
Research Mentors: Ali Ramadhan and Suyash Bire

## Scientific Background

Icy moons such as Europa and Enceladus contain liquid-water oceans beneath their ice shells, making them promising environments in the search for extraterrestrial life.

Silica nanoparticles have been detected in material ejected from Enceladus. Determining whether these particles originated from hydrothermal activity at the seafloor is important because such activity could provide evidence of a potentially habitable environment. Under certain chemical conditions, these particles grow as they travel through the ocean. If they originated at the seafloor, they must reach the ice shell before growing larger than the observed particle sizes. Therefore, investigating how ocean circulation affects their transit times can help assess whether they originated from hydrothermal activity.

## My Contribution

I analyzed particle trajectories from twelve numerical simulations of icy-moon oceans that Suyash Bire ran using Oceananigans.jl. I investigated how particle transport depends on ocean depth, seafloor heating, rotation rate and the particles' starting latitudes.

I developed Python code to calculate transit times and north–south displacements and compared their distributions across simulations. I also explored how transit times relate to theoretical predictions for rotating convection.

## Key Findings

Particles starting near the equator reached the upper ocean sooner in several simulations. I also found that the distribution of transit times varied with ocean heating and rotation, and that the location of seafloor heating may influence particle transport.

My transit-time analyses helped guide the research that led to a paper I coauthored. The study estimated that transport through Enceladus's ocean could take decades or more. This is much longer than the transit times of months to several years inferred from the observed particle sizes, challenging the proposed hydrothermal origin of the silica nanoparticles.

Publication: [Long Transit Time from the Seafloor to the Ice Shell on Enceladus (Zhang et al., 2025)](https://doi.org/10.1093/mnras/staf1008)

## Data Availability

The original simulation data are not included in this repository. The notebook includes the code and figures from my analysis.

See the [notebook](icy_moon_particle_transport.ipynb) for a detailed walkthrough of my research.
