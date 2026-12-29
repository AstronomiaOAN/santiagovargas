"""Ejercicios C.1 y C.3: predicción de fulguraciones con un catálogo SINTÉTICO.
Compara particiones y evalúa si el cambio temporal del indicador añade información.
Los datos no son observaciones: ilustran la metodología."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, brier_score_loss
rng = np.random.default_rng(7)
filas = []
for ar in range(500):                          # 500 regiones durante dos ciclos
    t0 = rng.uniform(0, 22); fase = np.sin(np.pi*(t0 % 11)/11)**2
    tam = rng.normal(0.6*fase, 0.6)            # tamaño (log del flujo)
    firma = rng.normal(size=6)                 # rasgos propios de la región, sin valor físico
    suerte = rng.normal(0, 1.1)                # propensión no observada
    crec = 0.0
    for k in range(40):                        # 40 muestras, una cada 6 h
        crec = 0.9*crec+rng.normal(0, 0.15); tam += 0.05*crec
        p = 1/(1+np.exp(-(-4.6+1.5*tam+1.6*crec+suerte)))
        filas.append([ar, t0+k*0.25/365, tam, crec, *(firma+rng.normal(0, .05, 6)), rng.random() < p])
D = np.array(filas, float); ar, t, y = D[:, 0], D[:, 1], D[:, -1].astype(int)
print(f"{len(y)} muestras, {100*y.mean():.1f} % positivas")
def evalua(train, test, cols, modelo):
    m = modelo.fit(D[train][:, cols], y[train]); p = m.predict_proba(D[test][:, cols])[:, 1]
    ref = y[train].mean()
    return roc_auc_score(y[test], p), 1-brier_score_loss(y[test], p)/np.mean((ref-y[test])**2)
azar = rng.random(len(y)) < .25
part = {"aleatoria": azar, "por región": np.isin(ar, rng.choice(500, 125, replace=False)), "por ciclo": t >= 11}
todo = list(range(2, 10))
print("\nC.1  Bosque aleatorio, todas las columnas\npartición    AUC    BSS")
for n, te in part.items():
    a, b = evalua(~te, te, todo, RandomForestClassifier(300, min_samples_leaf=3, random_state=0, n_jobs=2))
    print(f"{n:11s}  {a:.3f}  {b:+.3f}")
print("\nC.3  Regresión logística, partición por ciclo\npredictores        AUC    BSS")
for n, c in (("tamaño", [2]), ("tamaño + cambio", [2, 3])):
    a, b = evalua(~part["por ciclo"], part["por ciclo"], c, LogisticRegression())
    print(f"{n:17s}  {a:.3f}  {b:+.3f}")
