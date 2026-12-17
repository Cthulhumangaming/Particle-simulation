from view import *
from model import *
import random
import math

# Experiment of a box with charged particles colliding and electromagnetically attracting/repelling eachother. 
# The charge of each particle eventually neutralizes to the mean of all the particles' charge.

n = 5
particles = []
walls = []
for i in range(n):
    theta = i*2*math.pi/n
    u = Vec(math.cos(theta),math.sin(theta))
    pos = 8* random.random() * u 
    vel = 20 * u 
    p = Particle(1,pos,vel,0.5)
    p.charge = random.randint(-10, 10) / 10
    particles.append(p)
    #Creates a box for the particles
    walls.append((Vec(-10, 0), Vec(-1, 0)))
    walls.append((Vec(10, 0), Vec(1, 0)))
    walls.append((Vec(0, 8), Vec(0, 1)))
    walls.append((Vec(0, -8), Vec(0, -1)))
    for wall in walls:
        create_wall(canvas, wall) #Creates graphical representations for the walls
    set_particle_color_function(color_from_charge) #Setting the colour function for the particles

def forces(dt,particles):
    collision(dt, particles)
    coulomb_force(dt, particles)
    for wall in walls:
        wall_force(dt, particles, wall[1], wall[0])

simulation_loop(forces, 0.000005, particles)