def keccak256(data: bytes) -> bytes:
    RC=[0x1,0x8082,0x800000000000808A,0x8000000080008000,0x808B,0x80000001,0x8000000080008081,
        0x8000000000008009,0x8A,0x88,0x80008009,0x8000000A,0x8000808B,0x800000000000008B,
        0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,
        0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008]
    def rol(x,n): return ((x<<n)|(x>>(64-n)))&0xFFFFFFFFFFFFFFFF
    rate=136
    msg=bytearray(data); msg.append(0x01)
    while len(msg)%rate!=0: msg.append(0x00)
    msg[-1]^=0x80
    st=[[0]*5 for _ in range(5)]
    for off in range(0,len(msg),rate):
        blk=msg[off:off+rate]
        for i in range(rate//8):
            st[i%5][i//5]^=int.from_bytes(blk[i*8:i*8+8],'little')
        for rnd in range(24):
            C=[st[x][0]^st[x][1]^st[x][2]^st[x][3]^st[x][4] for x in range(5)]
            D=[C[(x-1)%5]^rol(C[(x+1)%5],1) for x in range(5)]
            for x in range(5):
                for y in range(5): st[x][y]^=D[x]
            x,y=1,0; cur=st[x][y]
            for t in range(24):
                x,y=y,(2*x+3*y)%5
                cur,st[x][y]=st[x][y],rol(cur,((t+1)*(t+2)//2)%64)
            for y in range(5):
                T=[st[x][y] for x in range(5)]
                for x in range(5): st[x][y]=T[x]^((~T[(x+1)%5])&T[(x+2)%5])
            st[0][0]^=RC[rnd]
    out=bytearray()
    for i in range(4): out+=st[i%5][i//5].to_bytes(8,'little')
    return bytes(out[:32])
def sel(sig): return '0x'+keccak256(sig.encode()).hex()[:8]
def topic(sig): return '0x'+keccak256(sig.encode()).hex()
