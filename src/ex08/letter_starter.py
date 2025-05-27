import sys


class Mem:
    
    def chitay(self, mail) -> str:
        with open('employees.tsv', 'r', encoding = 'utf-8') as f:
            stroki = f.read().splitlines()
            
        for i in stroki[1:]: # aaaaaaaaaaaaaaaaaaaaaaaa
            j = i.split('\t')
            if j[2] == mail:
                return j[0]
    
    def vvod(self) -> str:
        if len(sys.argv) != 2:
            sys.exit()
        name = sys.argv[1]
        return name
    
def main():
    mem = Mem()
    one = mem.vvod()
    two = mem.chitay(one)
    print(f'Dear {two.capitalize()}, welcome to our team. We are sure that it will be a pleasure to work with you. That’s a precondition for the professionals that our company hires.')
    
        
    
if __name__ == '__main__':
    main()