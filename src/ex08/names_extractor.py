#!/usr/bin/env python3
from sys import argv, exit


class Pika4y:
    '''4tenie, formatirovanie i zapis v fail'''
    def tiktok(self) -> str:
        '''input'''
        if len(argv) != 2:
            exit()
        lol = argv[1]
        return lol.lower()
    
    def otkritie(self, input_file) -> list:
        '''Otkritie, 4tenie faila, preobrazovanie i zapis v spisok'''
        with open(input_file, 'r', encoding = 'utf-8') as f:
            email = f.read().splitlines()
        
        spisok =[]
        for i in email:
            name_famil = i.split('@')[0]
            name, famil = name_famil.split('.')
            name = name.capitalize()
            famil = famil.capitalize()
            spisok.append(f'{name}\t{famil}\t{i}')
            
        return spisok
        
    def zapis(self, norm:list) -> None:
        '''otkritie faila i zapis v nego iz spiska'''
        with open('employees.tsv', 'w', encoding='utf-8') as f:
            f.write("Name\tSurname\tE-mail\n")
            f.write('\n'.join(norm))
            
            
def main():
    mem = Pika4y()
    one = mem.tiktok()    
    two = mem.otkritie(one)
    three = mem.zapis(two)
    
if __name__ == '__main__':
    main()
    
