print(True and False)
print(True or False)
print(not True)

# 1. false
# 2. true
# 3. false

# minēs vai dota izteiksme ir true or false

print(5 > 3 and 2 > 10)
print(5 > 3 or 2 > 10)

# rezultāts ir pareizs

lietus = False
ir_lietussargs = True
if lietus and not ir_lietussargs:
    print("Jāņem līdzi lietussargs")
elif lietus and ir_lietussargs:
    print("Nav jāņem līdzi lietussargs")
else:
    print("Saulains laiks, lietussargs nav nepieciešams")
# 1. Jāņem līdzi lietussargs
# 2. Nav jāņem līdzi lietussargs
# 3. Saulains laiks, lietussargs nav nepieciešams

limenis = 10
punkti = 50

if limenis >= 10 and punkti >= 50:
    print("Līmenis un punktu skaits ir pietiekams")
    if punkti >= 50:
        print("Bonuss atbloķēts!")
limenis = 12
punkti = 60

# kods kļuva par 1 rindu īsāks, jo abi nosacījumi ir patiesi
# Ligzdots if ir sliktāks par and, jo tas padara kodu garāku un grūtāk lasāmu.