import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# 1. Lectura de datos
datos = pd.read_csv('50A.csv', sep=',')
datos.columns = datos.columns.str.strip()

for col in datos.columns:
    datos[col] = pd.to_numeric(datos[col], errors='coerce')

# Limpieza independiente (descarta automáticamente la fila 2 donde vx está vacío)
grafA = datos[['tA', 'vxA']].dropna().reset_index(drop=True)
grafB = datos[['tB', 'vxB']].dropna().reset_index(drop=True)

t1, vx1 = grafA['tA'].to_numpy(float), grafA['vxA'].to_numpy(float)
t2, vx2 = grafB['tB'].to_numpy(float), grafB['vxB'].to_numpy(float)

# Desplazar t2 usando el tiempo inicial original de la esfera B (tB[0] = 0.317 s)
t2_origen = datos['tB'].dropna().iloc[0]
t2_desplazado = t2 - t2_origen

# 2. Modelo físico de velocidad horizontal: vx(t) = -Vmax · sin(ω·t + φ)
def velocidad_x(t, Vmax, w, phi):
    return -Vmax * np.sin(w * t + phi)

def ajustar_velocidad_x(t, vx):
    Vmax_est = np.max(np.abs(vx))
    ax_num = np.gradient(vx, t)
    w_est = np.max(np.abs(ax_num)) / Vmax_est if Vmax_est > 0 else 4.2
    
    # Estimación de fase en el primer punto válido
    sin_arg = np.clip(-vx[0] / Vmax_est, -1.0, 1.0)
    phi_est = np.arcsin(sin_arg) - w_est * t[0]
    if ax_num[0] > 0:
        phi_est = (np.pi - np.arcsin(sin_arg)) - w_est * t[0]

    p0 = [Vmax_est, w_est, phi_est]
    bounds = ([0, 0, -2*np.pi], [np.inf, np.inf, 2*np.pi])
    
    popt, pcov = curve_fit(velocidad_x, t, vx, p0=p0, bounds=bounds, maxfev=20000)
    perr = np.sqrt(np.diag(pcov))
    return popt, perr

# 3. Ejecución de los ajustes
(Vmax1, w1, phi1), (dVmax1, dw1, dphi1) = ajustar_velocidad_x(t1, vx1)
(Vmax2, w2, phi2), (dVmax2, dw2, dphi2) = ajustar_velocidad_x(t2_desplazado, vx2)

# 4. Impresión de resultados y comandos listos para Gnuplot
g = 9.81
for nombre, letra, (Vmax, w, phi), (dVmax, dw, dphi) in [
    ("ESFERA A (INCIDENTE) - VELOCIDAD X", "vA", (Vmax1, w1, phi1), (dVmax1, dw1, dphi1)),
    ("ESFERA B (RECEPTORA) - VELOCIDAD X", "vB", (Vmax2, w2, phi2), (dVmax2, dw2, dphi2))
]:
    L = g / (w**2)
    dL = L * (2 * dw / w)
    T = 2 * np.pi / w
    A_eq = Vmax / w
    print(f"\n--- {nombre} ---")
    print(f"Rapidez máx (Vmax) = {Vmax:.4f} ± {dVmax:.4f} m/s")
    print(f"Frecuencia (ω)     = {w:.4f} ± {dw:.4f} rad/s")
    print(f"Fase (φ)           = {phi:.4f} ± {dphi:.4f} rad")
    print(f"Amplitud eq. (A)   = {A_eq:.4f} m  |  Longitud (L) = {L:.4f} ± {dL:.4f} m")
    print(f"Comando Gnuplot   -> {letra}(x) = -{Vmax:.4f} * sin({w:.4f} * x + ({phi:.4f}))")