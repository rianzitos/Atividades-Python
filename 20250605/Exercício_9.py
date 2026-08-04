tempn = 0
febril = 0
febre = 0
febrea = 0
somat = 0
somatn = 0
somatfeb = 0
somatfebre = 0
somatfebalta = 0
somatotal = 0
somaqnt = 0

i = int(input("Qual a quantidade de pessoas? "))    
for i in range(i):
    temp = float(input("Qual sua temperatura? "))
    if temp <= 37.2:
        print("Você está com a temperatura normal")
        tempn = tempn + 1
        somatn = somatn + temp
    elif temp >= 37.3 and temp <= 38:
        print("Você está em estado febril")
        febril = febril + 1
        somatfeb = somatfeb + temp
    elif temp >= 38.1 and temp <= 39:
        print("Você está com febre")
        febre = febre + 1
        somatfebre = somatfebre + temp
    elif temp > 39:
        print("Você está com febre alta")
        febrea = febrea + 1
        somatfebalta = somatfebalta + temp

if tempn == 0:
    medianorm = tempn 
else:
    medianorm = somatn / tempn
if febril == 0:
    mediafebril = febril
else:
    mediafebril = somatfeb / febril
if febre == 0:
    mediafebre = febre
else:
    mediafebre = somatfeb / febre
if febrea == 0:
    mediafebrea = febrea
else:
    mediafebrea = somatfebalta / febrea

somatotal = medianorm + mediafebril + mediafebre + mediafebrea
somaqnt = tempn + febril + febre + febrea
media = somatotal / somaqnt



print(f"Há {tempn} pessoas com temperatura normal e a média é de {medianorm}")
print(f"Há {febril} pessoas em estado febríl e a média é de {mediafebril}")
print(f"Há {febre} pessoas com febre e a média é de {mediafebre}")
print(f"Há {febrea} pessoas com febre alta e a média é de {mediafebrea}")
print(f"A média de temperatura é de {media}")