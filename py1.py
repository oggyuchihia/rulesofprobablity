def six_sided_dice(a,b,total):
    prob_a=len(a)/len(total)
    prob_b=len(b)/len(total)
    a_and_b=a.intersection(b)
    prob_a_and_b=len(a_and_b)/len(total)
    prob_a_or_b=prob_a+prob_b-prob_a_and_b
    return prob_a_or_b

a={2,4,6}
b={3,4,5,6}
total={1,2,3,4,5,6}
print("probablity of both the event occuring together",six_sided_dice(a,b,total))