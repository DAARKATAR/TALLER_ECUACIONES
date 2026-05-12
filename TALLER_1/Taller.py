"""
================================================================================
TALLER 1: ECUACIONES DIFERENCIALES LINEALES - CRECIMIENTO POBLACIONAL
================================================================================
Descripcion:
Este script resuelve el problema donde una poblacion Po se duplica en 5 anos.
Se calcula el tiempo necesario para que la poblacion se triplique y cuadruplique.

Reglas de Negocio:
1. Modelado mediante dP/dt = kP.
2. Resolucion simbolica con SymPy.
3. Visualizacion profesional animada con Matplotlib.
4. Guardado automatico de la grafica final.
================================================================================
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import os

def resolver_ejercicio_1():
    # --------------------------------------------------------------------------
    # Paso 1. Plantear la ecuacion diferencial
    # --------------------------------------------------------------------------
    t = sp.symbols('t', real=True, nonnegative=True)
    k = sp.symbols('k', real=True)
    P = sp.Function('P')(t)
    edo = sp.Eq(P.diff(t), k * P)
    
    print("Paso 1. Plantear la ecuacion diferencial")
    print("dP/dt = kP")

    # --------------------------------------------------------------------------
    # Paso 2. Resolver la ecuacion diferencial
    # --------------------------------------------------------------------------
    P0 = sp.symbols('P0', real=True, positive=True)
    sol_general = sp.Eq(P, P0 * sp.exp(k * t))
    
    print("\nPaso 2. Resolver la ecuacion diferencial")
    print("La solucion general es:")
    sp.pprint(sol_general)

    # --------------------------------------------------------------------------
    # Paso 3. Determinar la constante k
    # --------------------------------------------------------------------------
    # P(5) = 2*P0 => exp(5k) = 2
    valor_k = sp.ln(2) / 5
    
    print("\nPaso 3. Determinar la constante k")
    print("Como P(5) = 2*P0, entonces:")
    print(f"k = ln(2)/5 ~= {valor_k.evalf():.6f} ")

    # --------------------------------------------------------------------------
    # Paso 4. Calcular los tiempos solicitados
    # --------------------------------------------------------------------------
    # Para triplicarse: P(t) = 3*P0 => exp(kt) = 3 => t = ln(3)/k
    t_triple = sp.ln(3) / valor_k
    # Para cuadruplicarse: P(t) = 4*P0 => exp(kt) = 4 => t = ln(4)/k
    t_cuadruple = sp.ln(4) / valor_k
    
    print("\nPaso 4. Calcular los tiempos solicitados")
    print(f"Tiempo para triplicarse: ln(3)/k ~= {t_triple.evalf():.2f} años")
    print(f"Tiempo para cuadruplicarse: ln(4)/k ~= {t_cuadruple.evalf():.2f} años")

    # --------------------------------------------------------------------------
    # Resultados Finales
    # --------------------------------------------------------------------------
    print("\n" + "="*50)
    print("RESULTADOS FINALES")
    print(f"* Tiempo para triplicarse: {t_triple.evalf():.2f} años")
    print(f"* Tiempo para cuadruplicarse: {t_cuadruple.evalf():.2f} años")
    print("="*50)

    # --------------------------------------------------------------------------
    # GRAFICACION ANIMADA PREMIUM (DARK MODE)
    # --------------------------------------------------------------------------
    from matplotlib.animation import FuncAnimation
    from matplotlib.lines import Line2D

    # Definimos una poblacion base arbitraria para visualizacion
    p0_val = 100
    modelo_final = p0_val * sp.exp(valor_k * t)
    
    t_max = float(t_cuadruple.evalf()) + 2
    t_vals = np.linspace(0, t_max, 200)
    p_func = sp.lambdify(t, modelo_final, 'numpy')
    p_vals = p_func(t_vals)

    # Configuracion de estilo oscuro
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
    fig.patch.set_facecolor('#0b0e14')
    ax.set_facecolor('#0b0e14')
    
    # Escalado
    y_min = p0_val * 0.9
    y_max = p0_val * 4.5
    ax.set_xlim(0, t_max)
    ax.set_ylim(y_min, y_max)
    
    ax.set_title('PROYECCION DE CRECIMIENTO: DUPLICACION CADA 5 AÑOS', fontsize=18, fontweight='bold', color='#ff007f', pad=30)
    ax.set_xlabel('Tiempo t (años)', fontsize=12, color='#ffffff')
    ax.set_ylabel('Poblacion P(t)', fontsize=12, color='#ffffff')
    
    # Elementos visuales
    line, = ax.plot([], [], color='#ff007f', linewidth=4, label='Curva de Crecimiento', zorder=4)
    points_scatter = ax.scatter([], [], color='#00ffcc', s=120, edgecolors='white', linewidth=2, zorder=10)
    
    puntos_interes = [
        (0, p0_val, 'P0'),
        (5, p0_val * 2, '2*P0 (5 años)'),
        (float(t_triple.evalf()), p0_val * 3, f'3*P0 ({float(t_triple.evalf()):.2f} años)'),
        (float(t_cuadruple.evalf()), p0_val * 4, f'4*P0 ({float(t_cuadruple.evalf()):.2f} años)')
    ]
    
    v_lines = [Line2D([ti, ti], [y_min, y_min], color='#ff9f1c', linestyle='--', alpha=0, linewidth=1.5) for ti, pi, l in puntos_interes]
    h_lines = [Line2D([0, 0], [pi, pi], color='#ff9f1c', linestyle='--', alpha=0, linewidth=1.5) for ti, pi, l in puntos_interes]
    
    for v in v_lines: ax.add_line(v)
    for h in h_lines: ax.add_line(h)
    
    texts = []
    anotaciones_hechas = set()

    def init():
        line.set_data([], [])
        points_scatter.set_offsets(np.empty((0, 2)))
        return line, points_scatter

    def update(frame):
        current_t = t_vals[frame]
        line.set_data(t_vals[:frame], p_vals[:frame])
        
        visible_t, visible_p = [], []
        
        for i, (ti, pi, label) in enumerate(puntos_interes):
            if current_t >= ti:
                visible_t.append(ti)
                visible_p.append(pi)
                v_lines[i].set_alpha(0.8)
                v_lines[i].set_ydata([y_min, pi])
                h_lines[i].set_alpha(0.8)
                h_lines[i].set_xdata([0, ti])
                
                if label not in anotaciones_hechas:
                    txt = ax.text(ti + 0.3, pi + (y_max-y_min)*0.02, label, color='white', fontweight='bold',
                            fontsize=10, zorder=10, bbox=dict(facecolor='#1a1f26', alpha=1.0, edgecolor='#ff9f1c', pad=3))
                    texts.append(txt)
                    anotaciones_hechas.add(label)
        
        if visible_t:
            points_scatter.set_offsets(np.c_[visible_t, visible_p])
            
        return [line, points_scatter] + v_lines + h_lines + texts

    ani = FuncAnimation(fig, update, frames=len(t_vals), init_func=init, 
                        blit=True, interval=15, repeat=False)
    
    ax.grid(True, linestyle=':', alpha=0.2, color='#ffffff')
    ax.legend(loc='upper left', frameon=True, facecolor='#1a1f26', edgecolor='#ff007f')
    
    # Guardar la grafica como imagen (captura del estado final)
    save_path = os.path.join(os.path.dirname(__file__), 'grafica.png')
    update(len(t_vals) - 1)
    plt.savefig(save_path, bbox_inches='tight', dpi=300, facecolor=fig.get_facecolor())
    print(f"\n[INFO] Grafica guardada exitosamente en: {save_path}")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    resolver_ejercicio_1()
