#!/usr/bin/env python3
from sys import argv, exit

class Rassilka:
    ''''''    
    def __init__(self):
        '''eto baza'''
        self.clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com', 'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com', 'elon@paypal.com', 'jessica@gmail.com']
        self.participants = ['walter@heisenberg.com', 'vasily@mail.ru', 'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com', 'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
        self.recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']
        
    def spam(self) -> list:        
        return list(set(self.clients) - set(self.recipients)) # elsi bi ne yslovie ya bi ih srazy v slovar zasynyl bi
    
    def ychastniki(self) -> list:
        return list(set(self.participants) - set(self.clients))
        
    def klient_ne_ychas(self) -> list:
        return list(set(self.clients) - set(self.participants))
    
    def vvod(self) -> str:
        '''input'''
        if len(argv) != 2:  
            exit()
            
        lal = argv[1]
        return lal.lower()
    
    def chto_vivod(self, zapros:str) -> list | None:
        '''v slovare po klu4y vizivaem function'''
        prikol_iz_stepika = {'call_center':self.spam(), 
                             'potential_clients':self.ychastniki(), 
                             'loyalty_program':self.klient_ne_ychas()}
        if zapros not in prikol_iz_stepika:
            raise ValueError("Invalid argument")
        return prikol_iz_stepika.get(zapros)
        

def main():
    '''sborka'''
    try:
        mem = Rassilka()
        user_input = mem.vvod()
        result = mem.chto_vivod(user_input)
        print(result)
    except Exception as e:
        print(f"Error: {e}")
        exit()

        
if __name__ == '__main__':
    main()
