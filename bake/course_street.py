# the course of the street map, on its own so that it can be drawn and driven in seconds
import math
FA,TB=150.,154.          # floor of your room, top of the neighbour's table
PA,PB=(117,-68.6),(-117,-81.5)   # the two telegraph poles, on the pavements
LX,LY,LR=112,103,29      # the street lamp and the turn round it
def lampring(z0,z1,n=12): return [(LX+LR*math.cos(math.radians(-90+360*i/n)),LY+LR*math.sin(math.radians(-90+360*i/n)),z0+(z1-z0)*i/n,14.5,'glow',-9 if 0<i<n else -4) for i in range(n+1)]
RUN=[(-296,14,FA,16,'tape'),(-294,36,FA,16,'tape'),(-283,60,FA,15.5,'tape'),(-262,73,FA+.02,13.5,'card'),(-236,74.5,FA+7,12.5,'card'),(-206,74,FA+17,12.5,'card'),(-182,74,FA+24.4,12.5,'card'),
 (-167,74,FA+25.2,13,'glow'),(-150,74,171.8,14,'glow'),(-120,71,160,14.5,'glow'),(-92,62,149.6,15,'glow',2),(-68,53,143.6,15,'glow'),(-54,49,142.6,15,'glow'),(-40,46.5,144.6,15,'air'),(-6,44,136.2,17,'glow'),(22,45,135.2,16,'glow'),(50,53,135.6,15,'glow'),(80,67.5,137.0,14.5,'glow'),
 *lampring(138.4,152.4),(140,74,154.2,13.5,'glow'),(165,74,TB+1.2,12.5,'card'),(184,74,TB+.9,12.5,'card'),(200,74,TB,13,'ttape'),(228,76,TB,14,'ttape'),(256,71,TB,14.5,'ttape'),(274,52,TB,14,'ttape'),(270,30,TB,13,'ttape'),(256,12,TB,12.5,'ttape'),(243,-8,TB,13,'ttape'),(243,-32,TB,14,'ttape'),(243,-54,TB,14,'ttape'),(228,-71,TB,13.5,'ttape'),(202,-74,TB+.02,12,'card'),(184,-74,TB+.9,11,'card'),
 (167,-74,TB+1.2,10,'wire'),(142,-71.5,153.0,9.5,'wire'),(PA[0],PA[1],153.4,9.5,'wire'),(88,-67,149.6,9.5,'wire'),(52,-68.5,145.6,9.5,'wire'),(12,-75,144,9.5,'wire'),(-28,-82.5,146,9.5,'wire'),(-66,-85.5,150.6,9.5,'wire'),(-94,-84.5,156.0,9.5,'wire'),(PB[0],PB[1],160.4,9.5,'wire'),(-142,-77,167.4,10,'wire'),
 (-167,-74,FA+25.2,11,'card'),(-184,-74,FA+24.2,12,'card'),(-206,-74,FA+17,12.5,'card'),(-240,-72,FA+5,13,'card'),(-260,-65,FA+.02,14,'card'),(-280,-49,FA,16,'tape'),(-292,-26,FA,16.5,'tape'),(-296,-6,FA,16,'tape')]
RAIL=dict(c=(256.5,12.5),u=(.84,-.543),hl=23,r=15)
def rail(n=80):
    (cx,cy),(ux,uy),hl,r=RAIL['c'],RAIL['u'],RAIL['hl'],RAIL['r']; vx,vy=-uy,ux; P=[]
    for sg in(1,-1):
        for i in range(n//4): t=-hl+2*hl*i/(n//4); P.append((cx+sg*(t*ux)+sg*(-r)*vx,cy+sg*(t*uy)+sg*(-r)*vy))
        for i in range(n//4): a=-math.pi/2+math.pi*i/(n//4); P.append((cx+sg*(ux*(hl+r*math.cos(a))+vx*r*math.sin(a)),cy+sg*(uy*(hl+r*math.cos(a))+vy*r*math.sin(a))))
    return P
