"""Print the #artboard-<id> of canvas boards: python3 board_link.py S9-Prodaja.dc.html ...
The id is the last 12 hex chars of cyrb53(file name), seed 0."""
import sys
M=0xffffffff
def imul(a,b): return (a*b)&M
def cyrb53(s,seed=0):
    h1=0xdeadbeef^seed; h2=0x41c6ce57^seed
    for ch in s:
        c=ord(ch)
        h1=imul(h1^c,2654435761); h2=imul(h2^c,1597334677)
    h1=imul(h1^(h1>>16),2246822507); h1^=imul(h2^(h2>>13),3266489909)
    h2=imul(h2^(h2>>16),2246822507); h2^=imul(h1^(h1>>13),3266489909)
    return 4294967296*(2097151&h2)+h1
for n in sys.argv[1:]: print(n, format(cyrb53(n),'x')[-12:])
