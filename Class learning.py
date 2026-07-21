# -*- coding: utf-8 -*-
"""
Created on Wed Jul  1 14:59:35 2026

@author: XSY
"""

class Robot:
    def __init__(self, name, color, weight):
        self.name = name
        self.color = color
        self.weight = weight
    
    def introduce_self(self):
        print("My name is " + self.name)

#r1 = Robot()
#r1.name = "Tom"
#r1.color = "red"
#r1.weight = 30

#r2 = Robot()
#r2.name = "Jerry"
#r2.color = "blue"
#r2.weight = 40

r1 = Robot("Tom", "red", 30)
r2 = Robot("Jerry", "blue", 40)

r1.introduce_self()
r2.introduce_self()
