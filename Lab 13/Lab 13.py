# -*- coding: utf-8 -*-
"""
Created on Sun Nov 23 16:11:47 2025

@author: marva
"""

filename="example.txt"
with open("F:\SEMESTER\python\example.txt","r") as file:
    text=file.read()

lines=text.splitlines()
words=text.split()
characters=list(text)

print("Lines:",len(lines))
print("Words:",len(words))
print("Characters:",len(characters))


filename="example.txt"
with open("F:\SEMESTER\python\example.txt","r") as file:
    lines=file.readlines()
print(lines)


import csv
with open("F:\SEMESTER\python\data-1.csv",'r') as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)
        
        
with open("F:/SEMESTER/python/file1.txt","r") as file1:
    data1=file1.read()
with open("F:/SEMESTER/python/file2.txt","r") as file2:
    data2=file2.read()
    
with open("merged.txt","w") as merged:
    merged.write(data1) 
    merged.write(data2)        