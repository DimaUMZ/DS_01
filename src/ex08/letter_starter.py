#!/usr/bin/env python3
from sys import argv, exit


class Mem:
    
    def chitay(self, mail:str) -> str:  # type: ignore
        '''input mail i ishy v faile i vivoshy im9I'''
        with open('employees.tsv', 'r', encoding = 'utf-8') as f:
            stroki = f.read().splitlines()
            
        for i in stroki[1:]: # Ybiraem pervyy stroky
            j = i.split('\t')
            if j[2] == mail:
                return j[0]
    
    def vvod(self) -> str:
        if len(argv) != 2:
            exit()
        name = argv[1]
        return name
    
def main():
    mem = Mem()
    one = mem.vvod()
    two = mem.chitay(one)
    print(f'Dear {two.capitalize()}, welcome to our team. We are sure that it will be a pleasure to work with you. That’s a precondition for the professionals that our company hires.')
    
        
    
if __name__ == '__main__':
    main()