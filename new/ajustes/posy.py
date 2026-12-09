import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# 1. Lectura de datos
datos = pd.read_csv('50A.csv', sep=',')
datos.columns = datos.columns.str.strip()

for col in datos.columns:
    datos[col] = pd.to_numeric(datos[col], errors='coerce')

# Limpieza independiente para Esfera A (incidente) y Esfera B (receptora)
grafA = datos[['tA', 'yA']].dropna().reset_index(drop=True)
grafB = datos[['tB', 'yB']].dropna().reset_index(drop=True)

t1, y1 = grafA['tA'].to_numpy(float), grafA['yA'].to_numpy(float)
t2, y2 = grafB['tB'].to_numpy(float), grafB['yB'].to_numpy(float)

# Desplazar t2 para que arranque en 0 s (igual que en la gráfica)
t2_desplazado = t2 - t2[0]

# 2. Modelo físico vertical del péndulo: y(t) = Ay · cos²(ω·t + φ) + y0
def posicion_y(t, Ay, w, phi, y0):
    return Ay * (np.cos(w * t + phi) ** 2) + y0

def ajustar_vertical(t, y):
    y0_est = np.min(y)
    Ay_est = np.max(y) - y0_est
    
    # Estimación de frecuencia angular a partir de la rapidez vertical máxima
    vy_num = np.gradient(y, t)
    # Derivada máxima de Ay*cos^2(wt) es Ay * w
    w_est = np.max(np.abs(vy_num)) / Ay_est if Ay_est > 0 else 4.2
    
    # Estimación de fase en t[0]
    cos_val = np.sqrt(np.clip((y[0] - y0_est) / Ay_est, 0.0, 1.0)) if Ay_est > 0 else 1.0
    phi_est = np.arccos(cos_val) - w_est * t[0]
    if vy_num[0] > 0:
        phi_est = -phi_est - 2 * w_est * t[0]

    p0 = [Ay_est, w_est, phi_est, y0_est]
    bounds = ([0, 0, -2*np.pi, -0.05], [np.inf, np.inf, 2*np.pi, 0.05])
    
    popt, pcov = curve_fit(posicion_y, t, y, p0=p0, bounds=bounds, maxfev=20000)
    perr = np.sqrt(np.diag(pcov))
    return popt, perr

# 3. Ejecución de los ajustes verticales
(Ay1, w1, phi1, y0_1), (dAy1, dw1, dphi1, dy0_1) = ajustar_vertical(t1, y1)
(Ay2, w2, phi2, y0_2), (dAy2, dw2, dphi2, dy0_2) = ajustar_vertical(t2_desplazado, y2)

# 4. Impresión de resultados y comandos listos para Gnuplot
g = 9.81
for nombre, letra, (Ay, w, phi, y0), (dAy, dw, dphi, dy0) in [
    ("ESFERA A (INCIDENTE) - VERTICAL", "h", (Ay1, w1, phi1, y0_1), (dAy1, dw1, dphi1, dy0_1)),
    ("ESFERA B (RECEPTORA) - VERTICAL", "k", (Ay2, w2, phi2, y0_2), (dAy2, dw2, dphi2, dy0_2))
]:
    L = g / (w**2)
    dL = L * (2 * dw / w)
    T = 2 * np.pi / w
    print(f"\n--- {nombre} ---")
    print(f"Altura máx (Ay) = {Ay:.4f} ± {dAy:.4f} m")
    print(f"Frecuencia (ω)  = {w:.4f} ± {dw:.4f} rad/s")
    print(f"Fase (φ)        = {phi:.4f} ± {dphi:.4f} rad")
    print(f"Offset (y0)     = {y0:.4f} ± {dy0:.4f} m")
    print(f"Longitud (L)    = {L:.4f} ± {dL:.4f} m | Período (T) = {T:.4f} s")
    print(f"Comando Gnuplot -> {letra}(x) = {Ay:.4f} * (cos({w:.4f} * x + ({phi:.4f})))**2 + ({y0:.4f})")