import CoolProp.CoolProp as CP
import matplotlib.pyplot as plt
import numpy as np
import math

# Constants
G = 9.81  # m/s^2
MFR = [0.3, 0.4, 0.5, 0.6]  # kg/s
C_v = 1.5  # Valve flow coefficient - adjusted to a more typical value
temp = 300  # K
Substance = 'N2O'
density = CP.PropsSI('D', 'T', temp, 'Q', 0, Substance)
dP_Valves = np.zeros(len(MFR))

# Convert density to kg/m³ if not already
SG = density/1000  # specific gravity (relative to water)

for i, mfr in enumerate(MFR):
    # Convert mass flow rate to volumetric flow rate
    Q = mfr/density  # m³/s
    Q = Q * 15850.4 # convert m³/s to GPM
    # Calculate pressure drop
    dP_Valve_psi = (Q/C_v)**2 * SG  # pressure drop in psi
    dP_Valves[i] = dP_Valve_psi
print(f"Pressure drops across valve (Psi): {dP_Valves}")

#New Comment dafadf git 