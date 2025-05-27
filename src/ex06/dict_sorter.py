class Veselo:
    '''delsem slovar i sortirovka po zna4eny(wtf) esli zna4eniy neskolko to po alfavity'''
    
    def __init__(self):
        '''iniciliziryem bazy'''
        self.list_of_tuples = []
        self.baza()    
    
    def baza(self) -> None:
        self.list_of_tuples = [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12')
        ]
        
    def sortir(self) -> None:
        '''sortirovka po zna4eniy...'''
        slovar = {country: int(value) for country, value in self.list_of_tuples}
        sorted_slovar = sorted(slovar.items(), key=lambda item: (-item[1], item[0]))
        for country, _ in sorted_slovar:
            print(country)
        
def main():
    mem = Veselo()  
    mem.sortir()    
                
if __name__ == '__main__':
   main()