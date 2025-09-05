#Conversor de horas minutos y segundos
#convirtiendo a formato HH:MM:SS

segundos = int(input("Ingresa los segundos a convertir: "))

horas = segundos // 3600
segundos_restantes = segundos % 3600

minutos = segundos_restantes // 60
seg = segundos_restantes % 60


print(f"El tiempo es: {horas:02d}:{minutos:02d}:{seg:02d}")

