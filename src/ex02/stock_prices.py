import sys


class Denyshka:
    '''klass dl9I otobrssheni9I stoimosti akcii'''
    
    def __init__(self):
        '''inicializaci9I bazi dannih, dobavil v argymenti klassa'''
        self.COMPANIES = {}
        self.STOCKS = {}
        self.baza_dannih() 
    
    def baza_dannih(self) -> None:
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
        if len(sys.argv) != 2:  
            sys.exit()
            
        company = sys.argv[1]
        return company.capitalize()
    
    def proverka(self, company: str) -> float | None:  
        '''snachala iz odnogo slovary9I po slu4y dostaem zna4enie, a potom iz vtorogo slovar9I po klu4y i otdaem'''
        if company not in self.COMPANIES:
            sys.stdout.write("Unknown company\n")
            return None
        else:
            abrivauta = self.COMPANIES.get(company)
            return self.STOCKS.get(abrivauta) # type: ignore sro9Ila na tip otda4i rygaets9I?
    
    
def main():
    '''sborka etogo gawwwwokoda'''
    mem = Denyshka()
    company_name = mem.get_zapros()  
    stoimost = mem.proverka(company_name) 
    
    if stoimost is not None:
        print(f"{stoimost:.2f}")

if __name__ == '__main__':
    main()