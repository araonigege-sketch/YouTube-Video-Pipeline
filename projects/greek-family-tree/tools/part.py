import sys,json
P=[p.strip() for p in open('script.md').read().split('\n\n') if p.strip()];S=[0,11,23,31,38,50,66,75,82,92,99,111,117,128,140]
for n in map(int,sys.argv[1:]):
    print('## PART',n)
    for i in range(S[n-1],S[n]): print(i,P[i])
