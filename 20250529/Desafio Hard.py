comprimento= float(input("digite o valor do cumprimento em centímentros"))
altura =float(input("digite o valor da altura"))
largura = float(input("digite a largura"))
consumo_diário= float(input("digite o valor do consumo diário"))
volume_cm3=altura*largura*comprimento
capacidade_litros = volume_cm3 / 1000
autonomia_dias=capacidade_litros/consumo_diário
consumo_diário =2*(comprimento*largura)
if autonomia_dias < 2:
    classificação=" consumo elevado"
elif autonomia_dias>=2 and autonomia_dias <= 7:
    classificaçao ="consumo moderado"
else:
    classificação = "consumo reduzido"

print ("\nResultados")
print(f"capacidade total do reservatório: {capacidade_litros:.2f}litros")
print (f"autonomia do reservatório: {autonomia_dias:.2f}dias")
print(f"classificação do consumo: {classificação}")