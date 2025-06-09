#!/usr/bin/env python3
def kek():
    with open("ds.csv", "r", encoding='utf-8') as mem, \
        open("ds.tsv", "w", encoding='utf-8') as lol:
            for tiktok in mem:
                magic_flag = False
                jopa = []   
                for lalka in tiktok:
                    if lalka == '"':
                        magic_flag = not magic_flag
                    if lalka == ',' and not magic_flag:
                        lalka = '\t'
                    jopa.append(lalka)
                lol.write(''.join(jopa))

    
if __name__ == '__main__':
    kek()
    
