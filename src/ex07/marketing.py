import sys

class Rassilka:
    ''''''    
    def __init__(self):
        '''inicializaci9I'''
        self.clients = []
        self.participants = []
        self.recipients = []
        self.baza()        
        
        
    def baza(self):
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
        if len(sys.argv) != 2:  
            sys.exit()
            
        lal = sys.argv[1]
        return lal.lower()
    
    def chto_vivod(self, zapros) -> list | None:
        '''v slovare po klu4y vizivaem function'''
        prikol_iz_stepika = {'call_center':self.spam(), 
                             'potential_clients':self.ychastniki(), 
                             'loyalty_program':self.klient_ne_ychas()}
        return prikol_iz_stepika.get(zapros)
        

def main():
    '''sborka'''
    mem = Rassilka()
    one = mem.vvod()
    two = mem.chto_vivod(one)
    if two is not None:
        print(two)
    else:
        print("Ne to vvodish, vnimatekney") # voobshe eto i ne nado bilo delat po zadaniy
        sys.exit(1)

        
if __name__ == '__main__':
    main()
