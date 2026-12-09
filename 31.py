print(5 == 5) #true
print(5 != 5) #false
print(10 > 3) #true
print(10 <= 3) #false
# True rādīja, ka 10 ir lielāks par 3, bet False rādīja, ka 10 nav mazāks vai vienāds ar 3.
print(5 == 5)

vecums = int(input("Cik Tev gadu? "))
if vecums >= 18:
    print("Tu esi pilngadīgs.")
elif vecums > 0:
    print("Tu esi nepilngadīgs.")
else:
    print("Ievadīji nepareizu vecumu.")

# 4 izvades
# Cik Tev gadu? 20 -> Tu esi pilngadīgs.
# Cik Tev gadu? 12 -> Tu esi nepilngadīgs.
# Cik Tev gadu? -5 -> Ievadīji nepareizu vecumu.
# Cik Tev gadu? 18 -> Tu esi pilngadīgs.
# Robežvērtība jāpārbauda atsevišķi, jo if vecums >= 18: pārbauda, vai vecums ir lielāks vai vienāds ar 18, bet elif vecums > 0: pārbauda tikai, vai vecums ir lielāks par 0.