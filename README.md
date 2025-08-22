# 🌿 EcoConsumo – Monitoramento de Água e Energia

O **EcoConsumo** é um projeto desenvolvido durante uma imersão em **Python** com foco em **análise de dados do dia a dia**.  
O objetivo é ajudar famílias a entender melhor o **consumo de água 💧** e **energia elétrica ⚡**, estimar o valor mensal da conta com base em **tarifas oficiais** e simular o impacto de pequenas reduções de consumo no bolso e no meio ambiente. 🌎  

---

## 🚀 Funcionalidades

- Entrada interativa de consumo semanal de **água (litros)** e **energia elétrica (kWh)**.  
- Organização dos dados em um **DataFrame (pandas)**.  
- Cálculo de **médias semanais** de consumo.  
- Estimativa do **consumo mensal aproximado** (base 4,33 semanas/mês).  
- Aplicação da **tarifa progressiva de água (Compesa)**.  
- Aplicação da **tarifa de energia elétrica (Neoenergia PE)**.  
- Geração de **gráficos de barras** com `matplotlib` para visualizar a evolução semanal.  
- Exibição de **dicas de economia personalizadas** com base no consumo.  
- Simulação de **10% de redução no consumo**, mostrando:  
  - Água economizada (litros)  
  - Energia economizada (kWh)  
  - CO₂ evitado (kg)  
  - Economia financeira aproximada (R$)  

---

## 🛠️ Tecnologias utilizadas

- **Python 3.10+**  
- [pandas](https://pandas.pydata.org/)  
- [matplotlib](https://matplotlib.org/)  

---

## 📊 Exemplo de uso

```bash
$ python ecoconsumo.py
🌿 Bem-vindo ao EcoConsumo!
Vamos analisar o seu consumo de água e energia nas últimas semanas.

Quantas semanas você deseja analisar? 4
Digite o consumo de ÁGUA (em litros) na semana 1: 1200
Digite o consumo de ENERGIA (em kWh) na semana 1: 65
...
