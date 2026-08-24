#Leer la nota de un esudiante y decir si aprobo o su aprendizaje es inicial.
from colorama import Fore, Style

grade = int(input("Ingresa la nota: "))
if grade >= 70:
    print(Fore.GREEN + "Usted aprobó.")
else:
    print(Fore.RED + "Su aprendizaje es inicial.")
print(Style.RESET_ALL)