#!/usr/bin/env python3
def data_types():
    a,b,c,d,e,f,r,t = 4, "lol", 4.5, True, [1,0,1], {1:"kek"}, (1,2,3), {1,2,3}
    print([type(i).__name__ for i in (a,b,c,d,e,f,r,t)])

if __name__ == '__main__':
    data_types()


