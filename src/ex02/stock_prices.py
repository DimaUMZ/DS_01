#!/usr/bin/env python3
from sys import argv, exit, stdout


class Denyshka:
    '''klass dl9I otobrssheni9I stoimosti akcii'''
    
    def __init__(self):
        '''baza dannih'''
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
        '''terminalniy input, vozvrashaem s zaglavnoy'''       
        if len(argv) != 2:  
            exit()
            
        company = argv[1]
        return company.capitalize()
    
    def proverka(self, company: str) -> float | None:  
        '''snachala iz odnogo slovary9I po slu4y dostaem zna4enie, a potom iz vtorogo slovar9I po klu4y i otdaem, esli ni4ego ne nashli to None'''
        if company not in self.COMPANIES:
            stdout.write("Unknown company\n") # Reshil poprobovat vmesto printa, ne ydobnaya figna, type nado 9Ivno propisivat dl9I vsego krome str
            return None
        else:
            abrivauta = self.COMPANIES.get(company)
            return self.STOCKS.get(abrivauta) # type: ignore sro9Ila na tip otda4i rygaets9I?
    
    
def main():
    '''sborka etogo vsego'''
    mem = Denyshka()
    company_name = mem.get_zapros()  
    stoimost = mem.proverka(company_name) 
    '''esli 4to to nashlos to vivodim, tyt y vseh oshibka potomy 4to vivod nyshno 2 4isla posle zap9Itoy'''
    if stoimost is not None:
        print(f"{stoimost:.2f}")

if __name__ == '__main__':
    main()