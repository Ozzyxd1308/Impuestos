# CALCULADORA DE IMPUESTO SOBRE LA RENTA #

# Ingresos de hasta 10.000 usd: 5% de impuesto
# Ingresos de 10.001 a 50.000: $500 fijos + 15% sobre el excedente de 10.000 usd
# Ingresos de 50.001 a 100.000: $6.500 fijos + 25% sobre el excedente de 50.000 usd
# Ingresos superiores a 100.000: $19.000 fijos + 35% sobre el excedente de 100.000 usd

try:
    ingreso_anual=float(input("Ingrese su salario anual: "))
    impuesto=0
    
    if ingreso_anual < 0:
        print("\nTu salario no puede ser negativo!")
    else:
        if ingreso_anual <= 10000:
            impuesto = ingreso_anual * 0.05
        elif ingreso_anual >= 10001 and ingreso_anual <=50000:
            excedente = ingreso_anual - 10000
            impuesto = 500 + 0.15 * excedente     
        elif ingreso_anual >= 50001 and ingreso_anual <= 100000:
            excedente = ingreso_anual - 50000
            impuesto = 6500 + 0.25 * excedente
        elif ingreso_anual >= 100000:
            excedente = ingreso_anual - 100000
            impuesto = 19000 + 0.35 * excedente
        print(f"\nPara un salario anual de ${ingreso_anual:.2f}, el impuesto a pagar es:${impuesto:.2f}")    
except ValueError:
    print("Introduce un valor numerico valido!")        
                
            
    