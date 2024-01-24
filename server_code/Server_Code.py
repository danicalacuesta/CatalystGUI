import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import anvil.mpl_util
import numpy as np
import random
import matplotlib.pyplot as plt
@anvil.server.callable
def cost_plot(testrun,runcost):
  x = [testrun]
  y = [runcost]
  
  # Plot it in the normal Matplotlib way
  plt.figure(figsize=(10,6))
  plt.scatter(x,y, color= "crimson", marker='o', s=300)
  plt.xlabel('Test Run', fontsize=30)  # You can adjust the font size (e.g., 14)
  plt.xticks(fontsize=20)
  plt.ylabel('Cost Catalyst', fontsize=30)
  plt.yticks(fontsize=20)
  plt.tight_layout()
  # Return this plot as a PNG image in a Media object, MPL means matplotlib
  return anvil.mpl_util.plot_image()


@anvil.server.callable
def catalyst_plot(testrun, runcatalyst):
  # Create random 
  x = [testrun]
  y = [runcatalyst]
  
  # Plot it in the normal Matplotlib way
  plt.figure(figsize=(10,6))
  plt.scatter(x,y, color= "crimson", marker='o', s=300)
  plt.xlabel('Test Run', fontsize=30)  # You can adjust the font size (e.g., 14)
  plt.xticks(fontsize=20)
  plt.ylabel('Performance Catalyst', fontsize=30)
  plt.yticks(fontsize=20)
  plt.tight_layout()
  # Return this plot as a PNG image in a Media object, MPL means matplotlib
  return anvil.mpl_util.plot_image()

@anvil.server.callable
def numpyperformance(TP_input, totalpressure, totalpressureH2, totalpressureO2, pressureinert, ext_rxn, partial_H2, partial_O2, partial_H20, Kb, h, mH2, mO2, kB2, I_H2, I_O2, percent, EN_P, Nelec_p, Ed_p, Oxo_p, WF_p, EN, Nelec, Ed, Oxo, WF, E_H_111, E_O_111, E_OH_111):
  
  #totalpressure= float(TP_input.text)*(10**5)
  totalpressureH2= float(HCOMP_input.text)* totalpressure
  totalpressureO2= float(OCOMP_input.text)*totalpressure
  pressureinert= (1-totalpressureH2-totalpressureO2)*totalpressure
  ext_rxn= min(2*totalpressureO2, totalpressureH2)*0.99
  partial_H2= (totalpressureH2- ext_rxn)/(totalpressureH2+totalpressureO2+pressureinert-0.5*ext_rxn)*totalpressure
  partial_O2= (totalpressureO2-0.5*ext_rxn)/(totalpressureH2+totalpressureO2+pressureinert-0.5*ext_rxn)*totalpressure
  partial_H20= (ext_rxn)/(totalpressureH2 + totalpressureO2 +pressureinert - 1/2*ext_rxn)*totalpressure
    
  kB = 1.38064852*10**(-23) # J/K, Boltzmann Constant
  h = 6.62607004*10**(-34) # J*s, Plank's Constants
  mH2 = 1.00784*2/(6.022*10**23)/1000 # kg, H2 Mass
  mO2 = 31.999/(6.022*10**23)/1000 # kg, O2 Mass
  kB2 = 8.617333262145*10**(-5) # eV/K, Boltzmann Constant
  I_H2 = mH2/4*(0.747277565*10**(-10))**2 # kg*m^2, H2 moment of inertia
  I_O2 = mO2/4*(1.239620627*10**(-10))**2 # kg*m^2, O2 moment of inertia

  percent = float(SM_input.text) / 100
  EN_p = selected_button_sec.data['EN_p']
  Nelec_p= selected_button_sec.data['Nelec_p']
  Ed_p= selected_button_sec.data['Ed_p']
  Oxo_p= selected_button_sec.data['Oxo_p']
  WF_p= selected_button_sec.data['WF_p']
  EN = percent*EN_p + (1-percent)*2.28
  Nelec = percent*Nelec_p + (1-percent)*10
  Ed = percent*Ed_p + (1-percent)*-2.4
  Oxo = percent*Oxo_p + (1-percent)*0.1
  WF = percent*WF_p + (1-percent)*5.30
  E_H_111 = 4.213030693027572 + -0.32727538*EN + 0.05669554*Nelec + -0.09761938*Ed + 0.11309732*Oxo + -0.87419596*WF
  E_O_111 = -11.956527141179059 + 1.50473495*EN + 0.68739438*Nelec + -0.41262222*Ed + -2.47668493*Oxo + -0.01832057*WF
  E_OH_111 = 3.9529494317252314 + -0.87687441*EN + -0.53206556*Nelec + 0.22864321*Ed + 0.72153466*Oxo + 0.72189822*WF

  #ab 10 decimal places for pi
  lamb_H = h/(2*np.pi*mH2*kB*TEMP_input)**(1/2)
  lamb_O = h/(2*np.pi*mO2*kB*TEMP_input)**(1/2)

  Zrot_H2 = (8*np.pi*I_H2*kB*(TEMP_input)/2/h**2) # H2 rotational partition function
  Zrot_O2 = (8*np.pi*I_O2*kB*(TEMP_input)/2/h**2) # O2 rotational partition function
  Ztrans_H2 = kB*(TEMP_input)/P_H2*1/lamb_H**3 # H2 translational partition function#11/28 BS idk why i started with this first

  #exp will be 2.7..., then **(-2*E_H_111/kB2/T)
  Ke_H = 1/(Zrot_H2*Ztrans_H2)* np.exp(-2*E_H_111/kB2/T) # missing vibrations
  Ke_O = 1/(Zrot_O2*Ztrans_O2)*np.exp(-2*E_O_111/kB2/T) # missing vibrations
  Ke_OH = np.exp(-E_OH_111/kB2/T) # missing vibrations
  tS_surf = (1 + (Ke_H*P_H2)**(1/2) + (Ke_O*P_O2)**(1/2) + Ke_OH *(Ke_H*P_H2*Ke_O*P_O2)**(1/2))**(-1)
  tH_surf = (Ke_H*P_H2)**(1/2)*tS_surf
  tO_surf = (Ke_O*P_O2)**(1/2)*tS_surf
  tOH_surf = Ke_OH*(Ke_H*P_H2*Ke_O*P_O2)**(1/2)*tS_surf
  #STOP HERE 
  catal_perf = np.log10(kB*T/h*tOH_surf*tH_surf)
  return catal_perf






  




