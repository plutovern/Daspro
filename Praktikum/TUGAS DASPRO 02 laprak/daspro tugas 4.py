def max2(a, b, c, d) :
    if a >= b and a >= c and a >= d :
         return a
    elif b >= a and b >= c and b >= d :
         return b
    elif c >= a and c >= b and c >= d : 
         return c
    else :
     return d

def min3(a , b, c , d) :
  if a <= b and a <= c and a <= d :
         return a
  elif b <= a and b <= c and b <= d :
         return b
  elif c <= a and c <= b and c <= d : 
         return c
  else :
     return d

def mean_olympique(o,p,q,r) :
     return (o+p+q+r - max2(o,p,q,r) - min3(o,p,q,r))/2

print(mean_olympique(15,12,50,20)) 