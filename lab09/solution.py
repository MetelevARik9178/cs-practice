import numpy as np
from pprint import pprint

def make_hours():
    return np.arange(0, 22, 3).tolist()

def vector_report(values):
    values = np.array(values)
    values = values.astype(float).tolist()
    return {
        'third': values[2],
        'last': values[-1],
        'middle': values[2:6],
        'every_second': values[::2],
        'reversed': values [::-1]
    }
    
def change_vector(values):
    values = np.array(values).astype(float)
    val_copy = values.copy()
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy.tolist()

def cap_above(values, limit):
    values = np.array(values)
    values[values > limit] = limit
    return values.tolist()

def celsius_to_fahrenheit(values):
    values = np.array(values)
    values = values * 9 / 5 + 32
    return values.tolist()