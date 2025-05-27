import sys


class Pika4y:
    
    def tiktok(self) -> str:
        if len(sys.argv) != 2:
            sys.exit()
        lol = sys.argv[1]
        return lol.lower()
    
    def otkritie(self, input_file) -> list:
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
    
