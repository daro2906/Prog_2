""" MA3.py

Student: David Rössner
Mail: david.rossner.2906@student.uu.se
Reviewed by: Liv 
Date reviewed: 26-09-2025

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc
import multiprocessing as mp 
import numpy as np

def approximate_pi(n): # Ex1
   
 # Create  list of n points between -1, 1
    tot_lst = [(random.uniform(-1, 1), random.uniform(-1, 1)) for x in range(n)]
    
    # map applies lambda function to every point in iterable and lambda calculates the distance to origin for every point 
    dis_lst = list(map(lambda p : p[0] **2 + p[1]**2, tot_lst))
    # filter the points which lies inside the circle with radius 1 
    cir_lst = list(filter(lambda x : x <= 1, dis_lst))
   
    cir_points = len(cir_lst)
    pi = 4*(cir_points/n)

    print(f'estimated pi for {n} dots = {pi}')
    
    return pi

'''
# Create plot for different values of n
n_list = [1000, 10000, 100000]

for n in n_list:
    
    # Create points 
    tot_lst = [(random.uniform(-1, 1), random.uniform(-1, 1)) for x in range(n)]
    cir_lst = []
    square_lst = []
    
    # Loop through list of tuples and append points to circle or square list depending on distance to origin
    for x, y in tot_lst:
        if x**2 + y**2 <= 1:
            cir_lst.append((x, y))        
        else:
            square_lst.append((x, y))
    
    # Create x and y coordinates inside or outside circle
    x_in, y_in = zip(*cir_lst)
    x_out, y_out = zip(*square_lst)
    
    # Plot figures 
    plt.figure(figsize = (5, 5))
    plt.plot()
    plt.scatter(x_in, y_in, color='red', s=10, label='inside')
    plt.scatter(x_out, y_out, color='blue', s=10, label='outside')
    plt.title('Points inside or outside circle')
    plt.legend()
    plt.show()
'''

            

def sphere_volume(n, d): #Ex2, approximation
# list comp, lambda, map, filter
    
    # Create  list of n points between -1, 1
    points = [np.random.uniform(-1, 1, d) for _ in range(n)]
    # map applies lambda function to every point and lambda calculates the distance to origin for every point 
    dis_lst = list(map(lambda p : sum(x*x for x in p), points))
    # filter the points which lies inside the circle with radius 1 
    sphere_lst = list(filter(lambda x : x <= 1, dis_lst))
    
    inside = len(sphere_lst)
    V = (inside/n) * 2**d
    #print(V)
    return V

def hypersphere_exact(d): #Ex2, real value
    # d is the number of dimensions of the sphere
    V = m.pi**(d/2)/m.gamma((d/2)+1)
    return V

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes

    # using the executor, loop is parallelized and vol is calculated np times from the n and d lists 
     with future.ProcessPoolExecutor() as ex:
         results = list(ex.map(sphere_volume, [n]*np, [d]*np))
     results = mean(results)
     
     return results
 
    # Also possible to do create runner 

#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    
     # Divide data points (n) with np to divide data among different parallel processes
     with future.ProcessPoolExecutor() as ex:
         results = list(ex.map(sphere_volume, [n//np]*np, [d]*np))
     results = mean(results)
     
     return results
    
def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 10000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(d)} m^{d} ")


    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(d)} m^{d} ")
    
    
    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range (10):
        sphere_volume(n,d)
    stop = pc()
    
    start2 = pc()
    avg_vol = sphere_volume_parallel1(n,d,np=10)
    stop2 = pc()
    time = stop2-start2
    
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    print(f"What is parallel time1?: {time}")
    print(f"What is avg parallel volume1?: {avg_vol}")
    
    
    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    
    start2 = pc()
    avg_vol = sphere_volume_parallel2(n,d,np=10)
    stop2 = pc()
    time = stop2-start2
    
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print(f"What is parallel time2?: {time}")
    print(f"What is avg parallel volume2?: {avg_vol}")
    
    # Time comparison between sequential and parallel
    # Ex3: parallel time runs faster than sequential 
    # Ex4: When dividing data among parallel processes, parallel time runs slower than sequential

# Output from a run down below:
'''
estimated pi for 1000 dots = 3.188
estimated pi for 10000 dots = 3.1316
estimated pi for 100000 dots = 3.14152
Actual volume of 2 dimentional sphere = 3.141592653589793 m^2 
Actual volume of 11 dimentional sphere = 1.8841038793898994 m^11 
Ex3: Sequential time of 11 and 100000: 9.89808428899778
What is parallel time1?: 12.28951400799997
What is avg parallel volume1?: 1.763328
Ex4: Sequential time of 11 and 1000000: 10.725602047001303
What is parallel time2?: 7.713345339001535
What is avg parallel volume2?: 1.82272
'''

if __name__ == '__main__':
	main()
