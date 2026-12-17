from tkinter import *
from model import *
import time

def lerp(x, a, b): #In this case, I map a value x in [a, b] to [0, 1] linearly
    return (x+b)/(b-a) 

def to_canvas_coords(canvas, u):
    h = canvas.winfo_reqheight()
    w = canvas.winfo_reqwidth()
    tu = u.get_coords()
    return Vec(h/20*tu[0]+w/2, -h/20*tu[1]+h/2)

#Returns a 24-bit hexadecimal RGB colour based on the charge of a particle, interpolating linearly from [-1, 1] to a linear gradient from blue to red
def color_from_charge(p):
    def to_hex(c): #This isn't robust but works for the purposes of converting 8-bit integers to hexadecimal with eventual leading zeroes
        h = hex(c)[2:]
        if len(h) == 1:
            h = '0'+h
        return h
    r = int(lerp(p.charge, -1, 1) * 255)
    b = int((1-lerp(p.charge, -1, 1)) * 255) #Red channel grows with the charge, blue channel diminishes. Purple is a neutral charge then

    return f'#{to_hex(r)}00{to_hex(b)}' #Tkinter uses a hexadecimal format for 24-bit RGB


 
root = Tk()
canvas = Canvas(root, bg="white", width=800, height=600)
canvas.pack()
color_of = lambda p: 'blue' #Default colour function that can be overwritten by experiments
def set_particle_color_function(in_func): #Allows experiments to overwrite the default colour function 
    global color_of
    color_of = in_func
    

def move_oval_to(o, u1, u2):
    u1_cords = to_canvas_coords(canvas, u1)
    u2_cords = to_canvas_coords(canvas, u2)

    canvas.coords(o, u1_cords.get_coords()[0], u1_cords.get_coords()[1], u2_cords.get_coords()[0], u2_cords.get_coords()[1])

def create_oval(canvas, particle, color_of):
    o = canvas.create_oval(0, 0, 0, 0, fill=color_of(particle)) #We added a way for particles to have colours based on their attributes
    move_oval_to(o, particle.bounding_box()[0], particle.bounding_box()[1])
    return o

#Graphically representing wall objects with unit arrows pointning from their origin, facing opposite to their normal (inwards, in our case)
def create_wall(canvas, wall): 
    p1 = to_canvas_coords(canvas, wall[0])
    p2 = to_canvas_coords(canvas, wall[0] - wall[1])
    canvas.create_line(p1.x, p1.y, p2.x, p2.y, arrow=LAST)

# Task (12/12): Define a function simulation_loop(f, timestep, particles)
def simulation_loop(f, timestep, particles):
    print(color_of)
    ovals = {}
    for p in particles:
        ovals[p] = create_oval(canvas, p, color_of)
    tm1 = time.time()
    while True: #This loop will be exited, since closing the Tkinter window crashes the program
        f(timestep, particles)
        for p in particles:
            p.inertial_move(timestep)
            canvas.itemconfig(ovals[p], fill=color_of(p)) #This updates the colour
            move_oval_to(ovals[p], p.bounding_box()[0], p.bounding_box()[1])

        t = time.time()
        if t - tm1 > 1/30: #Only when the difference in time since the last frame is greater than 1/30 does a new frame get drawn, giving roughly 30 FPS
            tm1 = t
            canvas.update()