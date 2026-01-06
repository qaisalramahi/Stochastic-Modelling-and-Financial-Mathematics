# We would have 2 unknowns (x1 being the price of the bond
# with risk free interest rate r and x2 being the 
# number of stocks at price s)
# and we would have 3 equations... involving Cu, Cd and Cm (middle for example)
# e^r * x1 + su * x2 = Cu
# e^r * x1 + sd * x2 = Cd
# e^r * x1 + sm * x2 = Cm
# So we would have an overdetermined system
# that can only be solved in the least squares sense
# so technically no it wouldnt work and thats the beauty
# of the Binomial model