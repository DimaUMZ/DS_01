#!/usr/bin/env python3
from sys import argv, exit

class Volan_de_mort:
    
    def __init__(self) -> None:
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
        
    def vvod(self) -> str | None:
        if (len(argv) != 2):
            exit()
        name = argv[1]
        # print(name)
        name_list = [i.strip() for i in name.split(',')]
        if '' in name_list:
            exit()
        # print(name_list)
        for i in name_list:
            pepka = self.preobrazovanie(i) # vizivaem funciy v cikle
            print(pepka)
    
    def preobrazovanie(self, name:str) -> str:
        item = name.strip() # eshe raz na vs9Ikiy sly4ai
        for company, ticker in self.COMPANIES.items():
            if item.lower() == company.lower():
                return f"{company} stock price is {self.STOCKS[ticker]}"
        
        for ticker in self.STOCKS:
            if item.upper() == ticker:
                for company, t in self.COMPANIES.items():
                    if t == ticker:
                        return f"{ticker} is a ticker symbol for {company}"

        return f"{item} is an unknown company or an unknown ticker symbol"
            
        
        
def main():
    mem = Volan_de_mort()
    mem.vvod()
    
    
if __name__== '__main__':
    main()