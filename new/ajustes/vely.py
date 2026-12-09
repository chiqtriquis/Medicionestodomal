import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# 1. Lectura de datos
datos = pd.read_csv('50A.csv', sep=',')
datos.columns = datos.columns.str.strip()

for col in datos.columns:
    datos[col] = pd.to_numeric(datos[col], errors='coerce')

# Limpieza independiente (descarta automáticamente la fila 2 donde vy está vacío)
grafA = datos[['tA', 'vyA']].dropna().reset_index(drop=True)
grafB = datos[['tB', 'vyB']].dropna().reset_index(drop=True)

t1, vy1 = grafA['tA'].to_numpy(float), grafA['vyA'].to_numpy(float)
t2, vy2 = grafB['tB'].to_numpy(float), grafB['vyB'].to_numpy(float)

# Desplazar t2 usando el tiempo inicial original de la esfera B (tB[0] = 0.317 s)
t2_origen = datos['tB'].dropna().iloc[0]
t2_desplazado = t2 - t2_origen

# 2. Modelo físico de velocidad vertical: vy(t) = -Vymax · sin(2·ω·t + 2·φ)
def velocidad_y(t, Vymax, w, phi):
    return -Vymax * np.sin(2 * w * t + 2 * phi)

def ajustar_velocidad_y(t, vy):
    Vymax_est = np.max(np.abs(vy))
    ay_num = np.gradient(vy, t)
    # La pendiente máxima de -Vymax*sin(2*w*t) es 2 * Vymax * w
    w_est = np.max(np.abs(ay_num)) / (2 * Vymax_est) if Vymax_est > 0 else 4.2
    
    # Estimación de fase en el primer punto válido
    sin_arg = np.clip(-vy[0] / Vymax_est, -1.0, 1.0)
    two_phi_est = np.arcsin(sin_arg) - 2 * w_est * t[0]
    if ay_num[0] > 0:
        two_phi_est = (np.pi - np.arcsin(sin_arg)) - 2 * w_est * t[0]
    phi_est = two_phi_est / 2.0

    p0 = [Vymax_est, w_est, phi_est]
    bounds = ([0, 0, -2*np.pi], [np.inf, np.inf, 2*np.pi])
    
    popt, pcov = curve_fit(velocidad_y, t, vy, p0=p0, bounds=bounds, maxfev=20000)
    perr = np.sqrt(np.diag(pcov))
    return popt, perr

# 3. Ejecución de los ajustes
(Vymax1, w1, phi1), (dVymax1, dw1, dphi1) = ajustar_velocidad_y(t1, vy1)
(Vymax2, w2, phi2), (dVymax2, dw2, dphi2) = ajustar_velocidad_y(t2_desplazado, vy2)

# 4. Impresión de resultados y comandos listos para Gnuplot
g = 9.81
for nombre, letra, (Vymax, w, phi), (dVymax, dw, dphi) in [
    ("ESFERA A (INCIDENTE) - VELOCIDAD Y", "vyA", (Vymax1, w1, phi1), (dVymax1, dw1, dphi1)),
    ("ESFERA B (RECEPTORA) - VELOCIDAD Y", "vyB", (Vymax2, w2, phi2), (dVymax2, dw2, dphi2))
]:
    L = g / (w**2)
    dL = L * (2 * dw / w)
    T = 2 * np.pi / w
    Ay_eq = Vymax / w
    print(f"\n--- {nombre} ---")
    print(f"Rapidez máx (Vymax) = {Vymax:.4f} ± {dVymax:.4f} m/s")
    print(f"Frecuencia (ω)      = {w:.4f} ± {dw:.4f} rad/s")
    print(f"Fase (φ)            = {phi:.4f} ± {dphi:.4f} rad")
    print(f"Altura eq. (Ay)     = {Ay_eq:.4f} m  |  Longitud (L) = {L:.4f} ± {dL:.4f} m")
    print(f"Comando Gnuplot    -> {letra}(x) = -{Vymax:.4f} * sin(2 * {w:.4f} * x + 2 * ({phi:.4f}))")