import numpy as np
import cmath

# Functions which generate objects on the plot

def line(start,direction,length,n,color=""):
    trange = np.linspace(0,length,n)
    return [start + t*direction for t in trange] + [color]

def hline(xstart,y,length,n,color=""):
    return line(complex(xstart,y),complex(1,0),length,n,color)

def vline(x,ystart,length,n,color=""):
    return line(complex(x,ystart),complex(0,1),length,n,color)

def grid(xlim, ylim, d, n, color=""):
    dx = d[0] if type(d) is tuple else d
    dy = d[1] if type(d) is tuple else d
    
    xpoints = np.arange(xlim[0], xlim[1] + dx,dx)
    ypoints = np.arange(ylim[0], ylim[1] + dy,dy)
    
    hlength = xlim[1] - xlim[0]
    vlength = ylim[1] - ylim[0]
    
    return [hline(xlim[0],y,hlength,n,color) for y in ypoints] + [vline(x,ylim[0],vlength,n,color) for x in xpoints]

def circle(c,r,n,color=""):
    j = complex(0,1)
    return [c + r*cmath.exp(j*theta) for theta in np.linspace(0,2*np.pi,n)] + [color]

def circles(centers,radii,n,color=""):
    if len(centers) != len(radii):
        raise Exception("List of centers and list of radii should have equal lengths")
        
    return [circle(centers[i],radii[i],n,color) for i in range(len(centers))]

# Smoothing functions

def sine_ease(frame):
    return -(np.cos(np.pi * frame) - 1)/2

def cubic_ease(frame):
    return 4*frame**3 if frame <= 1/2 else 1 - (-2*frame + 2)**3 / 2