from pyscript import document, display
import numpy as np

# Suppress matplotlib font logs
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt

day = []
absence = []



def calculate_attendance(e):
    document.getElementById('output').innerHTML = " "

    dayv = document.getElementById('days').value
    absencesv = document.getElementById('days_absent').value

    if dayv == '?' or absencesv == '':
        document.getElementById('output').innerHTML = 'Please Input the Correct Data'
        return
        
    
    day.append(dayv)
    absence.append(int(absencesv))

    plt.close('all')
    grap = plt.figure()
    plt.plot(day, absence, marker="o")
    plt.title('Absences of Student')
    plt.xlabel('Day of the Week')
    plt.ylabel('Absences')
    plt.show()
