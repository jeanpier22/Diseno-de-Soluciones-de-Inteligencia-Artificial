import numpy as np, pandas as pd
rng = np.random.default_rng(2026)
n = 5000

# ---------- 1. REGRESIÓN ----------
horas = rng.uniform(1, 10, n)
sueldo_exp = rng.uniform(0, 20, n)
publicidad = rng.uniform(1000, 10000, n)
temp = rng.uniform(15, 40, n)
df1 = pd.DataFrame({
    "horas_estudio": horas.round(2),
    "nota_examen": (8 + 1.9*horas + rng.normal(0, 1.2, n)).clip(0, 20).round(2),
    "anios_experiencia": sueldo_exp.round(1),
    "salario_mensual": (1500 + 320*sueldo_exp + rng.normal(0, 250, n)).round(2),
    "inversion_publicidad": publicidad.round(2),
    "ventas_mensuales": (5000 + 2.4*publicidad + rng.normal(0, 1800, n)).round(2),
    "temperatura_c": temp.round(1),
    "consumo_helados": rng.normal(300, 80, n).round(0),   # SIN linealidad (ruido independiente)
})
df1.to_csv("dataset1_regresion.csv", index=False)
print("Correlaciones regresión:")
for a, b in [("horas_estudio","nota_examen"),("anios_experiencia","salario_mensual"),
             ("inversion_publicidad","ventas_mensuales"),("temperatura_c","consumo_helados")]:
    print(f"  {a} vs {b}: r={df1[a].corr(df1[b]):.3f}")

# ---------- 2. CLASIFICACIÓN (Aprobado / Desaprobado de crédito) ----------
edad = rng.integers(21, 66, n)
ingreso = rng.normal(3500, 1200, n).clip(1000)
deuda = rng.uniform(0, 1, n).round(3)           # ratio deuda/ingreso
antig = rng.integers(0, 25, n)
score = rng.normal(650, 80, n).clip(300, 850).round(0)
z = 0.012*(score-650) + 0.0006*(ingreso-3500) - 3.0*(deuda-0.5) + 0.05*(antig-10) + rng.normal(0, 0.8, n)
df2 = pd.DataFrame({
    "edad": edad, "ingreso_mensual": ingreso.round(2), "ratio_deuda": deuda,
    "anios_antiguedad_laboral": antig, "score_crediticio": score.astype(int),
    "credito_aprobado": (z > 0).astype(int),
})
df2.to_csv("dataset2_clasificacion.csv", index=False)
print("\nClases:", df2.credito_aprobado.value_counts().to_dict())

# ---------- 3. CLUSTERING (segmentación de clientes, 4 grupos) ----------
centros = [(25, 25, 8), (30, 85, 3), (55, 20, 1), (60, 80, 12)]  # (ingreso k, gasto score, visitas)
filas = []
for (ing, gas, vis), m in zip(centros, [1500, 1375, 1125, 1000]):
    filas.append(np.column_stack([
        rng.normal(ing, 6, m), rng.normal(gas, 8, m), rng.normal(vis, 1.5, m).clip(0)]))
X = np.vstack(filas); rng.shuffle(X)
df3 = pd.DataFrame({"ingreso_anual_miles": X[:,0].round(1),
                    "puntaje_gasto": X[:,1].round(1).clip(1, 100),
                    "visitas_mes": X[:,2].round(0).astype(int)})
df3.insert(0, "id_cliente", range(1, len(df3)+1))
df3.to_csv("dataset3_clustering.csv", index=False)
print("Clustering filas:", len(df3))
