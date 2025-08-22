import pandas as pd
import matplotlib.pyplot as plt

print("🌿 Bem-vindo ao EcoConsumo!")
print("Vamos analisar o seu consumo de água e energia nas últimas semanas.\n")

def tarifa_agua_por_faixa(consumo_m3):
    if consumo_m3 <= 10:
        return 5.616
    elif consumo_m3 <= 20:
        return 4.191
    elif consumo_m3 <= 30:
        return 4.496
    else:
        return 8.082

TARIFA_ENERGIA_KWH = 0.95

while True:
    try:
        num_semanas = int(input("Quantas semanas você deseja analisar? "))
        if num_semanas > 0:
            break
        else:
            print("Por favor, digite um número maior que zero.")
    except:
        print("Entrada inválida. Digite apenas números inteiros.")

semanas = []
consumo_agua = []
consumo_energia = []

for i in range(1, num_semanas + 1):
    semanas.append(f"Semana {i}")

    while True:
        try:
            agua = float(input(f"Digite o consumo de ÁGUA (em litros) na semana {i}: "))
            consumo_agua.append(agua)
            break
        except:
            print("Entrada inválida. Digite apenas números (ex: 120.5).")

    while True:
        try:
            energia = float(input(f"Digite o consumo de ENERGIA (em kWh) na semana {i}: "))
            consumo_energia.append(energia)
            break
        except:
            print("Entrada inválida. Digite apenas números (ex: 65.3).")

df = pd.DataFrame({
    'Semana': semanas,
    'Água (L)': consumo_agua,
    'Energia (kWh)': consumo_energia
})

print("\n📋 Dados coletados:")
display(df)

media_agua_litros = df['Água (L)'].mean()
media_energia = df['Energia (kWh)'].mean()

print(f"\n📉 Média semanal de consumo de água: {media_agua_litros:.2f} litros")
print(f"📉 Média semanal de consumo de energia: {media_energia:.2f} kWh")

media_agua_m3 = media_agua_litros / 1000

semanas_no_mes = 4.33
consumo_agua_mensal_m3 = media_agua_m3 * semanas_no_mes
consumo_energia_mensal_kwh = media_energia * semanas_no_mes

tarifa_agua = tarifa_agua_por_faixa(consumo_agua_mensal_m3)

valor_agua = consumo_agua_mensal_m3 * tarifa_agua
valor_energia = consumo_energia_mensal_kwh * TARIFA_ENERGIA_KWH
valor_total = valor_agua + valor_energia

print(f"\n💰 Estimativa do consumo mensal aproximado:")
print(f"Água: {consumo_agua_mensal_m3:.2f} m³ -> R$ {valor_agua:.2f} (tarifa R$ {tarifa_agua:.3f} por m³)")
print(f"Energia: {consumo_energia_mensal_kwh:.2f} kWh -> R$ {valor_energia:.2f}")
print(f"Valor total estimado da conta: R$ {valor_total:.2f}")

plt.figure(figsize=(9, 4))
plt.bar(df['Semana'], df['Água (L)'], color='skyblue')
plt.title('Consumo Semanal de Água (L)')
plt.ylabel('Litros')
plt.xlabel('Semana')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 4))
plt.bar(df['Semana'], df['Energia (kWh)'], color='orange')
plt.title('Consumo Semanal de Energia Elétrica (kWh)')
plt.ylabel('kWh')
plt.xlabel('Semana')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

print("\n♻️ Dicas de economia com base no seu consumo:")

if media_agua_litros > 100:
    print("💧 Dica: Reduza o tempo de banho, corrija vazamentos e reutilize água sempre que possível.")
else:
    print("✅ Seu consumo de água está dentro de uma faixa sustentável!")

if media_energia > 50:
    print("⚡ Dica: Use lâmpadas LED, desligue aparelhos em stand-by e otimize o uso de eletrodomésticos.")
else:
    print("✅ Seu consumo de energia está dentro de uma faixa sustentável!")

reducao = 0.10
agua_economizada_litros = media_agua_litros * reducao * num_semanas
energia_economizada = media_energia * reducao * num_semanas
co2_evitado = energia_economizada * 0.085

print("\n🌍 Simulação de economia com 10% de redução no consumo:")
print(f"💧 Água economizada: {agua_economizada_litros:.2f} litros no total")
print(f"⚡ Energia economizada: {energia_economizada:.2f} kWh no total")
print(f"🌱 Emissão de CO₂ evitada: {co2_evitado:.2f} kg")

valor_economia_agua = (agua_economizada_litros / 1000) * tarifa_agua
valor_economia_energia = energia_economizada * TARIFA_ENERGIA_KWH
valor_economia_total = valor_economia_agua + valor_economia_energia

print(f"\n💸 Economia financeira aproximada com 10% de redução:")
print(f"Água: R$ {valor_economia_agua:.2f}")
print(f"Energia: R$ {valor_economia_energia:.2f}")
print(f"Total: R$ {valor_economia_total:.2f}")

print("\n✅ Obrigado por usar o EneAConsumo! Continue contribuindo com um mundo mais sustentável. 🌎")

