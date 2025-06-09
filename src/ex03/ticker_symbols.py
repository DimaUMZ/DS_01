#!/usr/bin/env python3
from sys import stdout, argv, exit


class Denyshka:
    '''da toshe samoe 4to i v ex02'''
    
    def __init__(self):
        '''sama baza'''
        self.COMPANIES = {
            'Apple': 'AAPL',
            'Microsoft': 'MSFT',
            'Netflix': 'NFLX',
            'Tesla': 'TSLA',
            'Nokia': 'NOK'
        }

        self.STOCKS = {
            'AAPL': 287.73,
            'MSFT': 173.79,
            'NFLX': 416.90,
            'TSLA': 724.88,
            'NOK': 3.37
        }

        
    def get_zapros(self) -> str:  
        '''input, bolshie bykvo otda4a'''      
        if len(argv) != 2:  
            exit()
            
        company = argv[1]
        return company.upper()
    
    def proverka_name(self, company: str) -> str | None:  
        '''proverka 4to vvedenoe ravno zna4eniyu slovar9I, vozvrashaem kly4'''
        if company not in self.STOCKS:
            stdout.write("Unknown company\n") 
            return None
        else:
            for key, value in self.COMPANIES.items():
                if value == company:
                    return key
                
    def vivod_deneg(self,company: str) -> float | None:
        '''ishem stoimost po kly4y, moshno bilo dobavit v funkciy proverka...'''
        pep = self.STOCKS.get(company)
        return pep
    
def main():
    '''sborka'''
    mem = Denyshka()
    company_name = mem.get_zapros()  
    stoimost = mem.vivod_deneg(company_name)
    company_name = mem.proverka_name(company_name)     
    
    if stoimost is not None:
        print(f"{company_name} {stoimost:.2f}")

if __name__ == '__main__':
    main()