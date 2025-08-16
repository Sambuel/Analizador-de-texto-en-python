introduccion = input("¡Hola!, Este es un analizador de texto, presiona enter para iniciar")
texto = input("ingresa cualquier texto: ").lower()

letra_uno = input("Ahora vas a ingresar 3 letras de tu eleccion, primero pon una primera letra:").lower()
letra_dos = input("Ingresa la segunda letra:").lower()
letra_tres = input("Ingresa la tercera letra:").lower()

letra_uno_unida = str(letra_uno)
letra_dos_unida = str(letra_dos)
letra_tres_unida = str(letra_tres)

print(f"Tu primera letra se repite {texto.count(letra_uno_unida)} veces en tu texto, tu segunda letra se repite "
      f"{texto.count(letra_dos_unida)} veces, tu tercera letra se repite {texto.count(letra_tres_unida)} veces.")


## Aqui esta la logica si se podria de decir asi, es la lagica para sacar el total de palabras en el texto proporcionado
longitud_de_texto = texto.split()
largo = longitud_de_texto
largo = len(largo)
print(f"Tu texto tiene un total de: {largo} palabras")


## logica para poder sacar la primera letra y la ultima letra del texto
primera_letra = texto[0]
segunds_letra = texto[-1]
print(f"La primera letra de tu texto es: {primera_letra}, y la ultima letra de tu texto es: {segunds_letra}")

## logica para poner el texto al reves
texto_al_reves = longitud_de_texto
texto_al_reves.reverse()

## logica para poner el texto al reves con espacios sin que se vea como una lista
texto_al_reves = " ".join(texto_al_reves)
print(f"Tu texto al reves se ve asi: {texto_al_reves}")

## logica para verificar si python esta en el texto
condicion = texto
verificacion = "python" in condicion

dic = {"la palabra Python aparece en tu texto?": verificacion}
print(dic)







