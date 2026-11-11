# -*- coding: utf-8 -*-
"""
Created on Thu Oct 22 13:24:27 2026

@author: Fabian Mink
"""

#Moodle: 
# Bewertungen -> Bewertungsübersicht -> Export
# Statt "OpenDocument-Datei" > "Textdatei" auswählen
# Nur den entsprechenden KT als Aktivität wählen
# Bewerten -> Alle Abgaben anzeigen

import csv
import math
import numpy as np
from matplotlib import pyplot as plt

filename = 'assignment_dummy_results.csv'
maxgrade = 20
passgrade = 5

firstnames = []
lastnames = []
grades = []

with open(filename, newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # Skip the header line
    for row in reader:
        try:
            value = float(row[6])
            firstnames.append(row[0])
            lastnames.append(row[1])
            grades.append(value)
            
        except ValueError:
            value = math.nan

            #Variant: Also append non-existing grades (and names)
            #firstnames.append(row[0])
            #lastnames.append(row[1])
            #grades.append(value)


passgrades = [grade for grade in grades if grade >= passgrade]
failgrades = [grade for grade in grades if grade < passgrade]
                
N = len(grades)
Npass = len(passgrades)
passrate = Npass/N

vals = np.arange(0, maxgrade+0.6, 0.5)
valsp = vals
bins = vals - 0.25
vals = vals[0:-1]

ret = plt.hist(grades, bins, color='b', rwidth=0.8)
plt.hist(passgrades, bins, color='g', rwidth=0.8)
plt.hist(failgrades, bins, color='r', rwidth=0.8)

ax = plt.gca()
ax.grid(visible=True)
ax.set_xlabel("Punktzahl")
ax.set_ylabel("Anzahl Teilnehmende")
ax.set_xticks(np.arange(0, maxgrade+1, 1)) 
ax.set_xticks(np.arange(0, maxgrade+0.5, 0.5), minor=True)
ax.set_xlim(0-0.5, maxgrade+0.5)

plt.savefig("erg_kt.png", dpi=300)


nums = ret[0]
cumnums = np.cumsum(nums)

plt.figure()

#Variante: "Prozent der Teilnehmenden, die höchstens xxx Punkte haben"
# plt.step(vals, cumnums/N * 100, where='post')
# plt.plot([passgrade, passgrade], [0, 100], 'r-')
# ax = plt.gca()

# ax.set_xticks(np.arange(0, maxgrade+1, 1)) 
# ax.set_xticks(np.arange(0, maxgrade+0.5, 0.5), minor=True)
# ax.grid(which='minor', alpha=0.4)

# ax.set_yticks(np.arange(0, 100+10, 10))  
# ax.grid(visible=True)
# ax.set_xlabel("Punktzahl")
# ax.set_ylabel("% Teilnehmende kumuliert")


#Variante: "Prozent der Teilnehmenden, die mindestens xxx Punkte haben"
vals = np.append([-0.5], vals)
cumnums = np.append(0,cumnums)
plt.step(vals+0.5, (1-cumnums/N) * 100, where='mid')  #post, pre, mid
plt.plot([passgrade, passgrade], [0, 100], 'k:')
plt.plot([0, maxgrade], [passrate*100, passrate*100], 'k:')
ax = plt.gca()

ax.set_xticks(np.arange(0, maxgrade+1, 1)) 
ax.set_xticks(np.arange(0, maxgrade+0.5, 0.5), minor=True)
ax.grid(which='minor', alpha=0.4)
ax.set_xlim(maxgrade, 0)
ax.set_ylim(0, 100)


ax.set_yticks(np.arange(0, 100+10, 10))  
ax.grid(visible=True)
ax.set_xlabel("Punktzahl")
ax.set_ylabel("% Teilnehmende kumuliert")

plt.savefig("erg_kt_kum.png", dpi=300)
