from ._anvil_designer import Test_RunTemplate
from anvil import *
import random
import anvil.tables as tables
import anvil.tables.query as q
import anvil.server

class Test_Run(Test_RunTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    # Any code you write here will run when the form opens.
    # anything with .data is a secondary metal and initialize data
    self.TRc_button_click_count=0
    self.runcost= []
    self.runcatalyst=[]
    self.catalystPerf=0
    self.Cost=0
    self.TI_button.data = {
            'EN_p': 1.54,
            'Nelec_p': 4,
            'Ed_p': 0.7,
            'Oxo_p': 1.0,
            'WF_p': 3.95,
            'Cost_p': 0.0111, # units $/g
            'MW_p': 47.867 #units g/mol
        }
    self.V_button.data = {
            'EN_p': 1.63,
            'Nelec_p': 5,
            'Ed_p': 0.4,
            'Oxo_p': 0.8,
            'WF_p': 4.10,
            'Cost_p': 0.357,
            'MW_p': 50.9415
        }
    self.Cr_button.data = {
            'EN_p': 1.66,
            'Nelec_p': 6,
            'Ed_p': -0.3,
            'Oxo_p': 0.6,
            'WF_p': 4.60,
            'Cost_p': 0.094,
            'MW_p': 51.9961
        }
    self.MN_button.data = {
            'EN_p': 1.55,
            'Nelec_p': 7,
            'Ed_p': -0.9,
            'Oxo_p': 0.4,
            'WF_p': 3.8,
            'Cost_p': 0.0182,
            'MW_p': 54.938044
        }
    self.FE_button.data = {
            'EN_p': 1.83,
            'Nelec_p': 8,
            'Ed_p': -0.8,
            'Oxo_p': 0.4,
            'WF_p': 4.30,
            'Cost_p': 0.0000424,
            'MW_p': 55.845
        }
    self.CO_button.data = {
            'EN_p': 1.88,
            'Nelec_p': 9,
            'Ed_p': -1.5,
            'Oxo_p': 0.4,
            'WF_p': 4.40,
            'Cost_p': 0.0328,
            'MW_p': 58.933195
        }
    self.NI_button.data = {
            'EN_p': 1.91,
            'Nelec_p': 10,
            'Ed_p': -1.6,
            'Oxo_p': 0.2,
            'WF_p': 4.50,
            'Cost_p': 0.0139,
            'MW_p': 58.6934
        }
    self.CU_button.data = {
            'EN_p': 1.90,
            'Nelec_p': 11,
            'Ed_p': -2.5,
            'Oxo_p': 0.2,
            'WF_p': 4.40,
            'Cost_p': 0.006,
            'MW_p': 63.546
        }
    self.ZR_button.data = {
            'EN_p': 1.33,
            'Nelec_p': 4,
            'Ed_p': 0.7,
            'Oxo_p': 0.8,
            'WF_p': 3.90,
            'Cost_p': 0.0357,
            'MW_p': 91.224
        }
    self.NB_button.data = {
            'EN_p' : 1.60,
			      'Nelec_p' : 5,
      			'Ed_p' : 0.1,
      			'Oxo_p' : 0.8,
      			'WF_p' : 4.00,
      			'Cost_p' : 0.0614,
      			'MW_p' : 92.90638,
        }
    self.MO_button.data = {
            "EN_p" : 2.16,
      			"Nelec_p" : 6,
      			"Ed_p" : -0.9,
      			"Oxo_p" : 0.6,
      			"WF_p" : 4.30,
      			"Cost_p" : 0.0401,
      			"MW_p" : 95.94,
        }
    self.TC_button.data = {
            "EN_p" : 1.90,
      			"Nelec_p" : 7,
      			"Ed_p" : -1.6,
      			"Oxo_p" : 0.5,
      			"WF_p" : 4.4,
      			"Cost_p" : 100,
      			"MW_p" : 98
        }
    self.RU_button.data = {
            "EN_p" : 2.20,
      			"Nelec_p" : 8,
      			"Ed_p" : -1.9,
      			"Oxo_p" : 0.4,
      			"WF_p" : 4.60,
      			"Cost_p" : 10.40,
      			"MW_p" : 101.07
        }
    self.RH_button.data = {
            "EN_p" : 2.28,
      			"Nelec_p" : 9,
      			"Ed_p" : -2.1,
      			"Oxo_p" : 0.3,
      			"WF_p" : 4.75,
      			"Cost_p" : 147,
      			"MW_p" : 102.9055
        }
    self.PD_button.data = {
            "EN_p" : 2.20,
      			"Nelec_p" : 10,
      			"Ed_p" : -1.8,
      			"Oxo_p" : 0.0,
      			"WF_p" : 4.80,
      			"Cost_p" : 49.5,
      			"MW_p" : 106.42
        }
    self.AG_button.data = {
            "EN_p" : 1.93,
      			"Nelec_p" : 11,
      			"Ed_p" : -4.0,
      			"Oxo_p" : 0.2,
      			"WF_p" : 4.30,
      			"Cost_p" : 0.521,
      			"MW_p" : 107.8682
        }
    self.HF_button.data = {
            "EN_p": 1.30,
      			"Nelec_p" : 4,
      			"Ed_p" : 0.7,
      			"Oxo_p" : 1.0,
      			"WF_p" : 3.50,
      			"Cost_p" : 0.9,
      			"MW_p" : 178.49
        }
    self.TA_button.data = {
            "EN_p" : 1.50,
      			"Nelec_p" : 5,
      			"Ed_p" : 0.3,
      			"Oxo_p" : 0.8,
      			"WF_p" : 4.10,
      			"Cost_p" : 0.298,
      			"MW_p" : 171.9449
        }
    self.W_button.data = {
            "EN_p" : 2.36,
      			"Nelec_p" : 6,
      			"Ed_p" : -0.8,
      			"Oxo_p" : 0.8,
      			"WF_p" : 4.50,
      			"Cost_p" : 0.0353,
      			"MW_p" : 183.84
        }
    self.RE_button.data = {
            "EN_p" : 1.90,
      			"Nelec_p" : 7,
      			"Ed_p" : -1.6,
      			"Oxo_p" : 0.5,
      			"WF_p" : 5.00,
      			"Cost_p" : 3.010,
      			"MW_p" : 186.207
        }
    self.OS_button.data = {
            "EN_p" : 2.20,
      			'Nelec_p' : 8,
      			'Ed_p' : -2.2,
      			'Oxo_p' : 0.4,
      			'WF_p' : 4.70,
      			'Cost_p' : 12,
      			'MW_p' : 190.2
        }
    self.IR_button.data = {
            'EN_p' : 2.20,
      			'Nelec_p' : 9,
      			'Ed_p' : -2.9,
      			'Oxo_p' : 0.4,
      			'WF_p' : 5.30,
      			'Cost_p' : 55.5,
      			'MW_p' : 192.22
        }
    self.PT_button.data = {
            'EN_p' : 2.28,
      			'Nelec_p' : 10,
      			'Ed_p' : -2.4,
      			'Oxo_p' : 0.1,
      			'WF_p': 5.30,
      			'Cost_p' :27.8,
      			'MW_p' : 195.084
        }
    self.AU_button.data = {
            "EN_p": 2.54,
      			"Nelec_p" : 11,
      			"Ed_p" : -3.4,
      			"Oxo_p" : 0.0,
      			"WF_p" : 4.30,
      			"Cost_p" : 44.8,
      			"MW_p" : 196.96657
        }
    # Initialize button click flags to False
    self.selected_button_prim= None
    self.selected_button_sec=None
  #click primary metal 
  def Pt_button_clicked(self, **event_args):
      """This method is called when this radio button is selected"""
      self.selected_button_prim= self.Pt_button

  def Ni_button_clicked(self, **event_args):
      """This method is called when this radio button is selected"""
      self.selected_button_prim= self.Ni_button
    
  #calculate cost of Pt ONLY
  def costpt(self, **event_args):
        """This method is called when this radio button is selected"""
        self.MW_mpt = 195.084
        self.mol_tot = 100
        self.percent = float(self.SM_input.text)/100
        self.mol_p = self.percent*self.mol_tot
        self.mol_m = (1 - self.percent) * self.mol_tot

        #if self.selected_button is not None:
        self.MW_p = self.selected_button_sec.data['MW_p']
        self.Cost_p = self.selected_button_sec.data['Cost_p']
        #else:
            # Set a default value if no button is selected
            #self.MW_p = 0
            #self.Cost_p = 0
        self.g_p = self.mol_p * self.MW_p
        self.g_m = self.mol_m * self.MW_mpt
        self.Cost = (self.g_p * self.Cost_p + self.g_m * 27.8) / (self.g_p + self.g_m)
        self.CC_label.text= self.Cost
  #Calculate cost of NI ONLY
  def costni(self, **event_args):
    self.MW_mni = 58.6934
    self.mol_tot = 100
    self.percent = float(self.SM_input.text) / 100
    self.mol_p = self.percent * self.mol_tot
    self.mol_m = (1 - self.percent) * self.mol_tot

    #if self.selected_button is not None:
    self.MW_p = self.selected_button_sec.data['MW_p']
    self.Cost_p = self.selected_button_sec.data['Cost_p']
    #else:
        # Set a default value if no button is selected
        #self.MW_p = 0
        #self.Cost_p = 0
    self.g_p = self.mol_p * self.MW_p
    self.g_m = self.mol_m * self.MW_mni
    self.Cost = (self.g_p * self.Cost_p + self.g_m * 0.0138) / (self.g_p + self.g_m)
    self.CC_label.text = self.Cost

  def perfCat_PT(self, **event_args):
    self.T= float(self.TEMP_input.text)
    self.pi=3.141592653589793
    self.totalpressure= float(self.TP_input.text)*(10**5)
    self.totalpressureH2= float(self.HCOMP_input.text)* self.totalpressure
    self.totalpressureO2= float(self.OCOMP_input.text)*self.totalpressure
    
    self.pressureinert= (1-self.totalpressureH2-self.totalpressureO2)*self.totalpressure
    self.ext_rxn= min(2*self.totalpressureO2, self.totalpressureH2)*0.99
    self.partial_H2= (self.totalpressureH2- self.ext_rxn)/(self.totalpressureH2+self.totalpressureO2+self.pressureinert-0.5*self.ext_rxn)*self.totalpressure
    self.partial_O2= (self.totalpressureO2-0.5*self.ext_rxn)/(self.totalpressureH2+self.totalpressureO2+self.pressureinert-0.5*self.ext_rxn)*self.totalpressure
    self.partial_H20= (self.ext_rxn)/(self.totalpressureH2 + self.totalpressureO2 +self.pressureinert - 1/2*self.ext_rxn)*self.totalpressure
    
    self.kB = 1.38064852*10**(-23) # J/K, Boltzmann Constant
    self.h = 6.62607004*10**(-34) # J*s, Plank's Constants
    self.mH2 = 1.00784*2/(6.022*10**23)/1000 # kg, H2 Mass
    self.mO2 = 31.999/(6.022*10**23)/1000 # kg, O2 Mass
    self.kB2 = 8.617333262145*10**(-5) # eV/K, Boltzmann Constant
    self.I_H2 = self.mH2/4*(0.747277565*10**(-10))**2 # kg*m^2, H2 moment of inertia
    self.I_O2 = self.mO2/4*(1.239620627*10**(-10))**2 # kg*m^2, O2 moment of inertia

    self.lamb_H = self.h/(2*self.pi*self.mH2*self.kB*self.T)**(1/2)
    self.lamb_O = self.h/(2*self.pi*self.mO2*self.kB*self.T)**(1/2)
    self.Zrot_H2 = (8*self.pi*self.I_H2*self.kB*self.T/2/self.h**2) # H2 rotational partition function
    self.Zrot_O2 = (8*self.pi*self.I_O2*self.kB*self.T/2/self.h**2) # O2 rotational partition function
    self.Ztrans_H2 = self.kB*self.T/self.partial_H2*1/self.lamb_H**3 # H2 translational partition function
    self.Ztrans_O2 = self.kB*self.T/self.partial_O2*1/self.lamb_O**3 # O2 translational partition function
    self.percent = float(self.SM_input.text) / 100
    self.EN_p = self.selected_button_sec.data['EN_p']
    self.Nelec_p= self.selected_button_sec.data['Nelec_p']
    self.Ed_p= self.selected_button_sec.data['Ed_p']
    self.Oxo_p= self.selected_button_sec.data['Oxo_p']
    self.WF_p= self.selected_button_sec.data['WF_p']
    self.EN = self.percent*self.EN_p + (1-self.percent)*2.28
    self.Nelec = self.percent*self.Nelec_p + (1-self.percent)*10
    self.Ed = self.percent*self.Ed_p + (1-self.percent)*-2.4
    self.Oxo = self.percent*self.Oxo_p + (1-self.percent)*0.1
    self.WF = self.percent*self.WF_p + (1-self.percent)*5.30
    #EH returns 0s for both functions, which is why they return the same value for both oh no
    self.E_H_111 = 4.213030693027572 + -0.32727538*self.EN + 0.05669554*self.Nelec + -0.09761938*self.Ed + 0.11309732*self.Oxo + -0.87419596*self.WF
    self.E_O_111 = -11.956527141179059 + 1.50473495*self.EN + 0.68739438*self.Nelec + -0.41262222*self.Ed + -2.47668493*self.Oxo + -0.01832057*self.WF
    self.E_OH_111 = 3.9529494317252314 + -0.87687441*self.EN + -0.53206556*self.Nelec + 0.22864321*self.Ed + 0.72153466*self.Oxo + 0.72189822*self.WF
    #WHAT IS EADS_H again?!!!! same as E_H_111-> EADS_H=>EAO_111, E_O_111->EADS_O,  ERXN=>E_OH_111
    self.Ke_H = 1/(self.Zrot_H2*self.Ztrans_H2)*2 #np.exp(-2*Eads_H/kB2/T) # missing vibrations OUT OF RANGE WHAT WHYYYY 
    self.Ke_H_pt2= self.Ke_H**(-2*self.E_H_111/self.kB2/self.T/0.6931471805599453)
    self.Ke_O = 1/(self.Zrot_O2*self.Ztrans_O2)*2 # np.exp(-2*Eads_O/kB2/T) # missing vibrations
    self.Ke_O_pt2= self.Ke_O**(-2*self.E_O_111/self.kB2/self.T/0.6931471805599453)
    self.Ke_OH = 2**(-(self.E_OH_111)/self.kB2/self.T/0.6931471805599453) # np.exp(-Erxn_OH/kB2/T) # missing vibrations
    self.tS_surf = (1 + (self.Ke_H*self.partial_H2)**(1/2) + (self.Ke_O*self.partial_O2)**(1/2) + self.Ke_OH*(self.Ke_H*self.partial_H2*self.Ke_O*self.partial_O2)**(1/2))**(-1)
    self.tH_surf = (self.Ke_H*self.partial_H2)**(1/2)*self.tS_surf
    self.tO_surf = (self.Ke_O*self.partial_O2)**(1/2)*self.tS_surf
    self.tOH_surf = self.Ke_OH*(self.Ke_H*self.partial_H2*self.Ke_O*self.partial_O2)**(1/2)*self.tS_surf
    

    self.x = self.kB*self.T/self.h*self.tOH_surf*self.tH_surf
    self.mag_cnt = 0
    if self.x > 10:
        while self.x > 10:
            self.x = self.x/10
            self.mag_cnt = self.mag_cnt + 1
    elif self.x < 1:
        while self.x < 1:
            self.x = self.x*10
            self.mag_cnt = self.mag_cnt - 1
        
    self.chunk = (self.x-1)/(self.x+1)
    

    ## equilibrium coverages
    self.catalystPerf = 2*(self.chunk + 1/3*self.chunk**3 + 1/5*self.chunk**5 + 1/7*self.chunk**7 + 1/9*self.chunk**9 + 1/11*self.chunk**11 + 1/13*self.chunk**13 + 1/15*self.chunk**15 + 1/17*self.chunk**17)/2.302585092994046 + self.mag_cnt
    self.CP_label.text= self.catalystPerf
    
  def perfCat_Ni(self, **event_args):
    self.T= float(self.TEMP_input.text)
    self.pi=3.141592653589793
    self.totalpressure= float(self.TP_input.text)*(10**5)
    self.totalpressureH2= float(self.HCOMP_input.text)* self.totalpressure
    self.totalpressureO2= float(self.OCOMP_input.text)*self.totalpressure
    
    self.pressureinert= (1-self.totalpressureH2-self.totalpressureO2)*self.totalpressure
    self.ext_rxn= min(2*self.totalpressureO2, self.totalpressureH2)*0.99
    self.partial_H2= (self.totalpressureH2- self.ext_rxn)/(self.totalpressureH2+self.totalpressureO2+self.pressureinert-0.5*self.ext_rxn)*self.totalpressure
    self.partial_O2= (self.totalpressureO2-0.5*self.ext_rxn)/(self.totalpressureH2+self.totalpressureO2+self.pressureinert-0.5*self.ext_rxn)*self.totalpressure
    self.partial_H20= (self.ext_rxn)/(self.totalpressureH2 + self.totalpressureO2 +self.pressureinert - 1/2*self.ext_rxn)*self.totalpressure
    
    self.kB = 1.38064852*10**(-23) # J/K, Boltzmann Constant
    self.h = 6.62607004*10**(-34) # J*s, Plank's Constants
    self.mH2 = 1.00784*2/(6.022*10**23)/1000 # kg, H2 Mass
    self.mO2 = 31.999/(6.022*10**23)/1000 # kg, O2 Mass
    self.kB2 = 8.617333262145*10**(-5) # eV/K, Boltzmann Constant
    self.I_H2 = self.mH2/4*(0.747277565*10**(-10))**2 # kg*m^2, H2 moment of inertia
    self.I_O2 = self.mO2/4*(1.239620627*10**(-10))**2 # kg*m^2, O2 moment of inertia

    self.lamb_H = self.h/(2*self.pi*self.mH2*self.kB*self.T)**(1/2)
    self.lamb_O = self.h/(2*self.pi*self.mO2*self.kB*self.T)**(1/2)
    self.Zrot_H2 = (8*self.pi*self.I_H2*self.kB*self.T/2/self.h**2) # H2 rotational partition function
    self.Zrot_O2 = (8*self.pi*self.I_O2*self.kB*self.T/2/self.h**2) # O2 rotational partition function
    self.Ztrans_H2 = self.kB*self.T/self.partial_H2*1/self.lamb_H**3 # H2 translational partition function
    self.Ztrans_O2 = self.kB*self.T/self.partial_O2*1/self.lamb_O**3 # O2 translational partition function
    self.percent = float(self.SM_input.text) / 100
    self.EN_p = self.selected_button_sec.data['EN_p']
    self.Nelec_p= self.selected_button_sec.data['Nelec_p']
    self.Ed_p= self.selected_button_sec.data['Ed_p']
    self.Oxo_p= self.selected_button_sec.data['Oxo_p']
    self.WF_p= self.selected_button_sec.data['WF_p']
    self.EN = self.percent*self.EN_p + (1-self.percent)*1.91
    self.Nelec = self.percent*self.Nelec_p + (1-self.percent)*10
    self.Ed = self.percent*self.Ed_p + (1-self.percent)*-1.6
    self.Oxo = self.percent*self.Oxo_p + (1-self.percent)*0.2
    self.WF = self.percent*self.WF_p + (1-self.percent)*4.5
    
    self.E_H_111 =  -2.226020380380351 + 0.67556302*self.EN + -0.00206256*self.Nelec + -0.04349742*self.Ed + -1.02433858*self.Oxo + 0.15960867*self.WF
    self.E_O_111 =  -16.996588072247526 + 1.92509039*self.EN + 0.48636318*self.Nelec + 0.13812323*self.Ed + -2.21438179*self.Oxo + 1.57681775*self.WF
    self.E_OH_111 = 15.827551542622002 + -2.45163976*self.EN + -0.92428652*self.Nelec + -0.98479147*self.Ed + -0.3735415*self.Oxo + -0.72630852*self.WF
    #WHAT IS EADS_H again?!!!! same as E_H_111-> EADS_H=>EAO_111, E_O_111->EADS_O,  ERXN=>E_OH_111
    self.Ke_H = 1/(self.Zrot_H2*self.Ztrans_H2)*2 #np.exp(-2*Eads_H/kB2/T) # missing vibrations OUT OF RANGE WHAT WHYYYY 
    self.Ke_H_pt2= self.Ke_H**(-2*self.E_H_111/self.kB2/self.T/0.6931471805599453)
    self.Ke_O = 1/(self.Zrot_O2*self.Ztrans_O2)*2 # np.exp(-2*Eads_O/kB2/T) # missing vibrations
    self.Ke_O_pt2= self.Ke_O**(-2*self.E_O_111/self.kB2/self.T/0.6931471805599453)
    self.Ke_OH = 2**(-(self.E_OH_111)/self.kB2/self.T/0.6931471805599453) # np.exp(-Erxn_OH/kB2/T) # missing vibrations
    self.tS_surf = (1 + (self.Ke_H*self.partial_H2)**(1/2) + (self.Ke_O*self.partial_O2)**(1/2) + self.Ke_OH*(self.Ke_H*self.partial_H2*self.Ke_O*self.partial_O2)**(1/2))**(-1)
    self.tH_surf = (self.Ke_H*self.partial_H2)**(1/2)*self.tS_surf
    self.tO_surf = (self.Ke_O*self.partial_O2)**(1/2)*self.tS_surf
    self.tOH_surf = self.Ke_OH*(self.Ke_H*self.partial_H2*self.Ke_O*self.partial_O2)**(1/2)*self.tS_surf
  
    self.x = self.kB*self.T/self.h*self.tOH_surf*self.tH_surf
    self.mag_cnt = 0
    if self.x > 10:
        while self.x > 10:
            self.x = self.x/10
            self.mag_cnt = self.mag_cnt + 1
    elif self.x < 1:
        while self.x < 1:
            self.x = self.x*10
            self.mag_cnt = self.mag_cnt - 1
        
    self.chunk = (self.x-1)/(self.x+1)
    

    ## equilibrium coverages
    self.catalystPerf = 2*(self.chunk + 1/3*self.chunk**3 + 1/5*self.chunk**5 + 1/7*self.chunk**7 + 1/9*self.chunk**9 + 1/11*self.chunk**11 + 1/13*self.chunk**13 + 1/15*self.chunk**15 + 1/17*self.chunk**17)/2.302585092994046 + self.mag_cnt
    self.CP_label.text= self.catalystPerf
  # stores data to the button when clicked
  def TI_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    # Access the stored variables directly from the 'data' attribute of the 'TI' button
    TI_data = self.TI_button.data
    EN_p = TI_data['EN_p']
    Nelec_p = TI_data['Nelec_p']
    Ed_p = TI_data['Ed_p']
    Oxo_p = TI_data['Oxo_p']
    WF_p = TI_data['WF_p']
    Cost_p = TI_data['Cost_p']
    MW_p = TI_data['MW_p']
    self.selected_button_sec = self.TI_button
  def V_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    V_data = self.V_button.data
    EN_p = V_data['EN_p']
    Nelec_p = V_data['Nelec_p']
    Ed_p = V_data['Ed_p']
    Oxo_p = V_data['Oxo_p']
    WF_p = V_data['WF_p']
    Cost_p = V_data['Cost_p']
    MW_p = V_data['MW_p']
    self.selected_button_sec = self.V_button
  def Cr_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Cr_data = self.Cr_button.data
    EN_p = Cr_data['EN_p']
    Nelec_p = Cr_data['Nelec_p']
    Ed_p = Cr_data['Ed_p']
    Oxo_p = Cr_data['Oxo_p']
    WF_p = Cr_data['WF_p']
    Cost_p = Cr_data['Cost_p']
    MW_p = Cr_data['MW_p']
    self.selected_button_sec = self.Cr_button
  def MN_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Mn_data = self.MN_button.data
    EN_p = Mn_data['EN_p']
    Nelec_p = Mn_data['Nelec_p']
    Ed_p = Mn_data['Ed_p']
    Oxo_p = Mn_data['Oxo_p']
    WF_p = Mn_data['WF_p']
    Cost_p = Mn_data['Cost_p']
    MW_p = Mn_data['MW_p']
    self.selected_button_sec = self.MN_button
  def FE_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Fe_data = self.FE_button.data
    EN_p = Fe_data['EN_p']
    Nelec_p = Fe_data['Nelec_p']
    Ed_p = Fe_data['Ed_p']
    Oxo_p = Fe_data['Oxo_p']
    WF_p = Fe_data['WF_p']
    Cost_p = Fe_data['Cost_p']
    MW_p = Fe_data['MW_p']
    self.selected_button_sec = self.FE_button
  def CO_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    CO_data = self.CO_button.data
    EN_p = CO_data['EN_p']
    Nelec_p = CO_data['Nelec_p']
    Ed_p = CO_data['Ed_p']
    Oxo_p = CO_data['Oxo_p']
    WF_p = CO_data['WF_p']
    Cost_p = CO_data['Cost_p']
    MW_p = CO_data['MW_p']
    self.selected_button_sec = self.CO_button
  def NI_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Ni_data = self.NI_button.data
    EN_p = Ni_data['EN_p']
    Nelec_p = Ni_data['Nelec_p']
    Ed_p = Ni_data['Ed_p']
    Oxo_p = Ni_data['Oxo_p']
    WF_p = Ni_data['WF_p']
    Cost_p = Ni_data['Cost_p']
    MW_p = Ni_data['MW_p']
    self.selected_button_sec = self.NI_button
  def CU_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Cu_data = self.CU_button.data
    EN_p = Cu_data['EN_p']
    Nelec_p = Cu_data['Nelec_p']
    Ed_p = Cu_data['Ed_p']
    Oxo_p = Cu_data['Oxo_p']
    WF_p = Cu_data['WF_p']
    Cost_p = Cu_data['Cost_p']
    MW_p = Cu_data['MW_p']
    self.selected_button_sec = self.CU_button
  def ZR_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Zr_data = self.ZR_button.data
    EN_p = Zr_data['EN_p']
    Nelec_p = Zr_data['Nelec_p']
    Ed_p = Zr_data['Ed_p']
    Oxo_p = Zr_data['Oxo_p']
    WF_p = Zr_data['WF_p']
    Cost_p = Zr_data['Cost_p']
    MW_p = Zr_data['MW_p']
    self.selected_button_sec = self.ZR_button
  def NB_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Nb_data = self.NB_button.data
    EN_p = Nb_data['EN_p']
    Nelec_p = Nb_data['Nelec_p']
    Ed_p = Nb_data['Ed_p']
    Oxo_p = Nb_data['Oxo_p']
    WF_p = Nb_data['WF_p']
    Cost_p = Nb_data['Cost_p']
    MW_p = Nb_data['MW_p']
    self.selected_button_sec = self.NB_button
  def MO_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Mo_data = self.MO_button.data
    EN_p = Mo_data['EN_p']
    Nelec_p = Mo_data['Nelec_p']
    Ed_p = Mo_data['Ed_p']
    Oxo_p = Mo_data['Oxo_p']
    WF_p = Mo_data['WF_p']
    Cost_p = Mo_data['Cost_p']
    MW_p = Mo_data['MW_p']
    self.selected_button_sec = self.MO_button
  def TC_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Tc_data = self.TC_button.data
    EN_p = Tc_data['EN_p']
    Nelec_p = Tc_data['Nelec_p']
    Ed_p = Tc_data['Ed_p']
    Oxo_p = Tc_data['Oxo_p']
    WF_p = Tc_data['WF_p']
    Cost_p = Tc_data['Cost_p']
    MW_p = Tc_data['MW_p']
    self.selected_button_sec = self.TC_button
  def RU_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Ru_data = self.RU_button.data
    EN_p = Ru_data['EN_p']
    Nelec_p = Ru_data['Nelec_p']
    Ed_p = Ru_data['Ed_p']
    Oxo_p = Ru_data['Oxo_p']
    WF_p = Ru_data['WF_p']
    Cost_p = Ru_data['Cost_p']
    MW_p = Ru_data['MW_p']
    self.selected_button_sec = self.RU_button
  def RH_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Rh_data = self.RH_button.data
    EN_p = Rh_data['EN_p']
    Nelec_p = Rh_data['Nelec_p']
    Ed_p = Rh_data['Ed_p']
    Oxo_p = Rh_data['Oxo_p']
    WF_p = Rh_data['WF_p']
    Cost_p = Rh_data['Cost_p']
    MW_p = Rh_data['MW_p']
    self.selected_button_sec = self.RH_button
  def PD_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Pd_data = self.PD_button.data
    EN_p = Pd_data['EN_p']
    Nelec_p = Pd_data['Nelec_p']
    Ed_p = Pd_data['Ed_p']
    Oxo_p = Pd_data['Oxo_p']
    WF_p = Pd_data['WF_p']
    Cost_p = Pd_data['Cost_p']
    MW_p = Pd_data['MW_p']
    self.selected_button_sec = self.PD_button
  def AG_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Ag_data = self.AG_button.data
    EN_p = Ag_data['EN_p']
    Nelec_p = Ag_data['Nelec_p']
    Ed_p = Ag_data['Ed_p']
    Oxo_p = Ag_data['Oxo_p']
    WF_p = Ag_data['WF_p']
    Cost_p = Ag_data['Cost_p']
    MW_p = Ag_data['MW_p']
    self.selected_button_sec = self.AG_button
  def HF_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Hf_data = self.HF_button.data
    EN_p = Hf_data['EN_p']
    Nelec_p = Hf_data['Nelec_p']
    Ed_p = Hf_data['Ed_p']
    Oxo_p = Hf_data['Oxo_p']
    WF_p = Hf_data['WF_p']
    Cost_p = Hf_data['Cost_p']
    MW_p = Hf_data['MW_p']
    self.selected_button_sec = self.HF_button
  def TA_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Ta_data = self.TA_button.data
    EN_p = Ta_data['EN_p']
    Nelec_p = Ta_data['Nelec_p']
    Ed_p = Ta_data['Ed_p']
    Oxo_p = Ta_data['Oxo_p']
    WF_p = Ta_data['WF_p']
    Cost_p = Ta_data['Cost_p']
    MW_p = Ta_data['MW_p']
    self.selected_button_sec = self.TA_button
  def W_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    W_data = self.W_button.data
    EN_p = W_data['EN_p']
    Nelec_p = W_data['Nelec_p']
    Ed_p = W_data['Ed_p']
    Oxo_p = W_data['Oxo_p']
    WF_p = W_data['WF_p']
    Cost_p = W_data['Cost_p']
    MW_p = W_data['MW_p']
    self.selected_button_sec = self.W_button
  def RE_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Re_data = self.RE_button.data
    EN_p = Re_data['EN_p']
    Nelec_p = Re_data['Nelec_p']
    Ed_p = Re_data['Ed_p']
    Oxo_p = Re_data['Oxo_p']
    WF_p = Re_data['WF_p']
    Cost_p = Re_data['Cost_p']
    MW_p = Re_data['MW_p']
    self.selected_button_sec = self.RE_button
  def OS_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    OS_data = self.OS_button.data
    EN_p = OS_data['EN_p']
    Nelec_p = OS_data['Nelec_p']
    Ed_p = OS_data['Ed_p']
    Oxo_p = OS_data['Oxo_p']
    WF_p = OS_data['WF_p']
    Cost_p = OS_data['Cost_p']
    MW_p = OS_data['MW_p']
    self.selected_button_sec = self.OS_button
  def IR_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Ir_data = self.IR_button.data
    EN_p = Ir_data['EN_p']
    Nelec_p = Ir_data['Nelec_p']
    Ed_p = Ir_data['Ed_p']
    Oxo_p = Ir_data['Oxo_p']
    WF_p = Ir_data['WF_p']
    Cost_p = Ir_data['Cost_p']
    MW_p = Ir_data['MW_p']
    self.selected_button_sec = self.IR_button
  def PT_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Pt_data = self.PT_button.data
    EN_p = Pt_data['EN_p']
    Nelec_p = Pt_data['Nelec_p']
    Ed_p = Pt_data['Ed_p']
    Oxo_p = Pt_data['Oxo_p']
    WF_p = Pt_data['WF_p']
    Cost_p = Pt_data['Cost_p']
    MW_p = Pt_data['MW_p']
    self.selected_button_sec = self.PT_button
  def AU_button_clicked(self, **event_args):
    """This method is called when this radio button is selected"""
    Au_data = self.AU_button.data
    EN_p = Au_data['EN_p']
    Nelec_p = Au_data['Nelec_p']
    Ed_p = Au_data['Ed_p']
    Oxo_p = Au_data['Oxo_p']
    WF_p = Au_data['WF_p']
    Cost_p = Au_data['Cost_p']
    MW_p = Au_data['MW_p']
    self.selected_button_sec = self.AU_button

  def TRc_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    self.TRc_button_click_count += 1
    testrun = list(range(1, self.TRc_button_click_count + 1))
    if self.selected_button_prim == self.Pt_button:
        self.costpt()
        self.perfCat_PT()
    elif self.selected_button_prim == self.Ni_button:
        self.costni()
        self.perfCat_Ni()
    else:
        # Display an error message or handle the case when no button is selected
        self.CC_label.text = "Please select a metal button first."
    self.runcost.append(self.Cost)  # Append the cost to the list
    self.runcatalyst.append(self.catalystPerf)
    media_obj = anvil.server.call('cost_plot', testrun, self.runcost)
    media_obj1= anvil.server.call('catalyst_plot',testrun, self.runcatalyst)
    self.image_2.source = media_obj
    self.image_1.source=media_obj1
        
    


    
   