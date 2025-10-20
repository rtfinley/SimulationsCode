"""
Writing code to roughly size tanks for a given burn time. 

Step 0: Define constants and parameters (Fuel MFR, Oxidizer MFR, ullage fraction, densities)
Step 1: Choose Burn time
Step 3: Calculate fuel tank volume based on mass flow rate and burn time (add 25% margin)
Step 4: Estimate pressurant volume based on ullage fraction
Step 5: Max pressure set at 1000 psi
Step 6: Output Fuel Tank size
Step 7: Calculate Oxidizer tank volume based on flow rate and burn time (add 25% margin)
Step 8: Create a .eng thrust profile for the engine (roughly)
Step 9: Output tank lengths, Diameters, and .eng file corresponding to burn time
"""

import CoolProp.CoolProp as CP
import numpy as np

OD = 4.5 #inches
t = 0.125 #inches
ID = OD - 2*t #inches
ID_m = ID * 0.0254 #meters
fuel_density = CP.PropsSI('D','T',300,'P',4.137e+6,'Ethanol') #kg/m^3
oxidizer_density = CP.PropsSI('D','T',300,'Q',0,'N2O') #kg/m^3
Fuel_MFR = 0.2 #kg/s
Ox_MFR = 0.6 #kg/s
Burn_time = [5, 6, 7, 8, 9, 10, 11, 12] #seconds
ullage_fraction = 0.1 #10% ullage
ullage_fraction_pressurant = 0.4 #20% of ullage is for pressurant

for burn in Burn_time:
    # Fuel Tank Calculations
    fuel_volume = (Fuel_MFR * burn) * 1.25 / fuel_density  # m^3
    fuel_tank_volume = fuel_volume / (1 - ullage_fraction_pressurant)  # m^3
    fuel_tank_length = fuel_tank_volume / (np.pi * (ID_m/2)**2)  # m
    
    # Blowdown Calculations
    Minimum_pressure = 2.689e+6  # Pa (300 psi minimum pressure)
    V2 = fuel_tank_volume  # Total tank volume (V2 at end of burn)
    V1 = fuel_tank_volume - fuel_volume  # Initial ullage volume (V1)
    P1 = Minimum_pressure * V2 / V1  # Initial pressure needed
    
    # Convert to more readable units
    P1_psi = P1 / 6894.76  # Convert Pa to psi
    Minimum_pressure_psi = Minimum_pressure / 6894.76  # Convert Pa to psi
    

    # Oxidizer Tank Calculations
    oxidizer_volume = (Ox_MFR * burn) * 1.25 / oxidizer_density #m^3
    oxidizer_tank_volume = oxidizer_volume / (1 - ullage_fraction) #m^3
    oxidizer_tank_length = oxidizer_tank_volume / (np.pi * (ID_m/2)**2) #m
    Oxidizer_tank_length = oxidizer_tank_length + .15 #add some extra length for head and bottom

    print(f"Burn Time: {burn} s")
    print(f"Fuel Tank Volume: {fuel_tank_volume:.3f} m^3, Length: {fuel_tank_length:.3f} m")
    print(f"Blowdown - Initial Pressure: {P1_psi:.1f} psi, Final Pressure: {Minimum_pressure_psi:.1f} psi")
    print(f"Blowdown Ratio: {P1_psi/Minimum_pressure_psi:.1f}:1")
    print(f"Oxidizer Tank Volume: {oxidizer_tank_volume:.3f} m^3, Length: {oxidizer_tank_length:.3f} m")
    print("--------------------------------------------------")
