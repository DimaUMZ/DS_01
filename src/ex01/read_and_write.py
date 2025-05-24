def kek():
    with open("ds.csv", "r", encoding='utf-8') as mem, \
        open("ds.tsv", "w", encoding='utf-8') as lol:
        for tiktok in mem:
            lal = tiktok.replace(',','\t')
            lol.write(lal)

   
if __name__ == '__main__':
    kek()