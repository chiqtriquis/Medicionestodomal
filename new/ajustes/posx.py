import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# 1. Lectura de datos
datos = pd.read_csv('50A.csv', sep=',')
datos.columns = datos.columns.str.strip()

for col in datos.columns:
    datos[col] = pd.to_numeric(datos[col], errors='coerce')

# Limpieza independiente para Esfera A (incidente) y Esfera B (receptora)
grafA = datos[['tA', 'xA']].dropna().reset_index(drop=True)
grafB = datos[['tB', 'xB']].dropna().reset_index(drop=True)

t1, x1 = grafA['tA'].to_numpy(float), grafA['xA'].to_numpy(float)
t2, x2 = grafB['tB'].to_numpy(float), grafB['xB'].to_numpy(float)

# 2. Modelo físico de 3 parámetros (x0 = 0 fijo en el punto de equilibrio)
def posicion_x(t, A, w, phi):
    return A * np.cos(w * t + phi)

def ajustar_pendulo(t, x):
    A_est = np.max(np.abs(x))
    v_num = np.gradient(x, t)
    w_est = np.max(np.abs(v_num)) / A_est if A_est > 0 else 4.0
    
    cos_arg = np.clip(x[0] / A_est, -1.0, 1.0)
    phi_est = np.arccos(cos_arg) - w_est * t[0]
    if v_num[0] > 0:
        phi_est = -phi_est - 2 * w_est * t[0]

    p0 = [A_est, w_est, phi_est]
    bounds = ([0, 0, -2*np.pi], [np.inf, np.inf, 2*np.pi])
    
    popt, pcov = curve_fit(posicion_x, t, x, p0=p0, bounds=bounds, maxfev=20000)
    perr = np.sqrt(np.diag(pcov))
    return popt, perr

# 3. Ejecución de ajustes
(A1, w1, phi1), (dA1, dw1, dphi1) = ajustar_pendulo(t1, x1)
t2_desplazado = t2 - t2[0]
(A2, w2, phi2), (dA2, dw2, dphi2) = ajustar_pendulo(t2_desplazado, x2)
# 4. Impresión de resultados y comandos listos para Gnuplot
g = 9.81
for nombre, letra, (A, w, phi), (dA, dw, dphi) in [
    ("ESFERA A (INCIDENTE)", "f", (A1, w1, phi1), (dA1, dw1, dphi1)),
    ("ESFERA B (RECEPTORA)", "g", (A2, w2, phi2), (dA2, dw2, dphi2))
]:
    L = g / (w**2)
    dL = L * (2 * dw / w)
    T = 2 * np.pi / w
    print(f"\n--- {nombre} ---")
    print(f"Amplitud (A)   = {A:.4f} ± {dA:.4f} m")
    print(f"Frecuencia (ω) = {w:.4f} ± {dw:.4f} rad/s")
    print(f"Fase (φ)       = {phi:.4f} ± {dphi:.4f} rad")
    print(f"Longitud (L)   = {L:.4f} ± {dL:.4f} m | Período (T) = {T:.4f} s")
    print(f"Comando Gnuplot -> {letra}(x) = {A:.4f} * cos({w:.4f} * x + ({phi:.4f}))")