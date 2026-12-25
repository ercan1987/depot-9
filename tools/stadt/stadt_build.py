from haus_c import *
import time; t0=time.time()
for x in P_.HAUS: haus(x)
print('Häuser',len(P_.HAUS),'%.0fs'%(time.time()-t0))
exec(open('loch_c.py').read()); exec(open('ubahn_c.py').read()); LOECHER+=USCH; exec(open('boden_c.py').read()); exec(open('moebel_c.py').read().split('strassenrand()\nfor x,z,nx')[0]); exec(open('orte_c.py').read()); exec('strassenrand()\nfor x,z,nx'+open('moebel_c.py').read().split('strassenrand()\nfor x,z,nx')[1])
ubahn_netz(); lampenkarte()
exec(open('schreib_c.py').read())
