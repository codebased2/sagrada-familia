"""Construction order. Each number is an edit frame, 24 per second. Dates are
mapped in barcelona.STARTS. Within each bay the individual lifts are inferred."""
def lateral(side,j):
    # Southern portion, Sardenya, is already over a storey high in the 1985 aerial.
    return 704+round(j*3.16)+(0 if side<0 else 6)
def fust(j,u,sign):
    if j<=3:return 731.+j*3.191+1.165*sign+(1.814 if u<10 else 0.)
    if j==4:return 756.62+1.216*sign
    if j in [5,6]:
        # Dark cylindrical cages can be seen in place by 1999. Outer
        # colonnade and the four great porphyry columns progress separately.
        return 786.91+2.631*(j==6)+sign*1.454+(4.391 if u==7.5 else .0)
    return 795.812+sign*1.289
def volta(j,s,i):
    if i==2:return 781.121+1.613*j+.68*s
    return 762.372+1.713*j+.722*s-i*.75
def altell(s,j):return 757.387+1.687*j+s
def clot(j):return 811.021+1.271*j

