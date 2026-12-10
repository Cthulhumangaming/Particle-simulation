from view import *
import math
from random import random

# Experiments of randomly generated three-body scenarios (three particles gravitationally influencing eachother). 
# Most scenarios are quite uninteresting since most of the time the particles simply fly offscreen. 

particles = []

for i in range(3):
    mass = random()*30 + 1
    position = Vec(8*(random()*2 - 1), 8*(random()*2 - 1))
    velocity = Vec(2*(random()*2 - 1), 2*(random()*2 - 1))
    radius = mass/30
    particle = Particle(mass, position, velocity, radius)
    particles.append(particle)


simulation_loop(gravity, 0.00005, particles, None)