class Veselo:
    """preobrazovanie korteshey d slovar"""
    
    def __init__(self):
        '''inicializiryem bazy'''
        self.list_of_tuples = []
        self.baza()    
    
    def baza(self) -> None:
        '''baza danih'''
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
          
    def obrabotka(self) -> None:
        '''poidee 2 fynkcii dolshno bit no mne len, proveryam est li cifra v slovare, esli est' to strany dobavlyaem v spisok k strane'''
        slovar = {}
        for name, number in self.list_of_tuples:
            if number in slovar:
                slovar[number].append(name)
            else:
                slovar[number] = [name]
        '''dva cikla esli stran neskolko'''
        for number in slovar:
            for name in slovar[number]:
                print(f"'{number}' : '{name}'")
                
                
def main():
    '''sborka'''
    mem = Veselo()
    mem.obrabotka()
            
    
if __name__ == '__main__':
    main()