"""
================================================================================
TALLER 4: ECUACIONES DIFERENCIALES LINEALES - CULTIVO DE BACTERIAS
================================================================================
Descripcion:
Este script resuelve el crecimiento de un cultivo de bacterias donde se conoce
que hay 400 bacterias a las 3 horas y 2000 bacterias a las 10 horas.

Reglas de Negocio:
1. Modelado mediante dP/dt = kP.
2. Resolucion simbolica con SymPy.
3. Visualizacion profesional con Matplotlib.
================================================================================
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

def resolver_ejercicio_4():
    # --------------------------------------------------------------------------
    # Paso 1. Plantear la ecuación diferencial
    # --------------------------------------------------------------------------
    t = sp.symbols('t', real=True, nonnegative=True)
    k = sp.symbols('k', real=True)
    P = sp.Function('P')(t)
    edo = sp.Eq(P.diff(t), k * P)
    
    print("Paso 1. Plantear la ecuacion diferencial")
    print("dP/dt = kP")

    # --------------------------------------------------------------------------
    # Paso 2. Resolver la ecuación diferencial (Solución General)
    # --------------------------------------------------------------------------
    P0 = sp.symbols('P0', real=True, positive=True)
    modelo = sp.Eq(P, P0 * sp.exp(k * t))
    
    print("\nPaso 2. Resolver la ecuacion diferencial")
    print("La solucion general es:")
    sp.pprint(modelo)

    # --------------------------------------------------------------------------
    # Paso 3. Determinar k y P0 usando las condiciones
    # --------------------------------------------------------------------------
    # P(3) = 400 y P(10) = 2000
    # Dividiendo: e^(7k) = 5 => k = ln(5)/7
    valor_k = sp.ln(5) / 7
    # P0 = 400 / exp(3k)
    valor_p0 = 400 / sp.exp(3 * valor_k)
    
    print("\nPaso 3. Determinar k y P0 usando las condiciones")
    print("P(3) = 400 y P(10) = 2000")
    print(f"k = ln(5)/7 ~= {valor_k.evalf():.6f}")
    print(f"P0 = 400 / e^(3k) ~= {valor_p0.evalf():.2f}")

    # --------------------------------------------------------------------------
    # Paso 4. Escribir el modelo final
    # --------------------------------------------------------------------------
    modelo_final = valor_p0 * sp.exp(valor_k * t)
    
    print("\nPaso 4. Escribir el modelo final")
    sp.pprint(sp.Eq(P, modelo_final))

    # --------------------------------------------------------------------------
    # Resultados Finales
    # --------------------------------------------------------------------------
    print("\n" + "="*50)
    print("RESULTADOS FINALES")
    print(f"* Número inicial de bacterias: {valor_p0.evalf():.2f}")
    print("="*50)

    # --------------------------------------------------------------------------
    # GRAFICACIÓN ANIMADA PREMIUM (DARK MODE)
    # --------------------------------------------------------------------------
    from matplotlib.animation import FuncAnimation
    from matplotlib.lines import Line2D

    t_vals = np.linspace(0, 12, 200)
    p_func = sp.lambdify(t, modelo_final, 'numpy')
    p_vals = p_func(t_vals)

    # Configuración de estilo oscuro
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
    fig.patch.set_facecolor('#0b0e14')
    ax.set_facecolor('#0b0e14')
    
    # Re-escalado
    y_min = float(valor_p0) * 0.9
    y_max = 2500
    ax.set_xlim(0, 12)
    ax.set_ylim(y_min, y_max)
    
    ax.set_title('DINAMICA ANIMADA: CULTIVO BACTERIANO', fontsize=18, fontweight='bold', color='#9467bd', pad=30)
    ax.set_xlabel('Tiempo $t$ (horas)', fontsize=12, color='#ffffff')
    ax.set_ylabel('Cantidad de Bacterias $P$', fontsize=12, color='#ffffff')
    
    # Elementos visuales
    line, = ax.plot([], [], color='#9467bd', linewidth=4, label='Modelo $P(t)$', zorder=4)
    points_scatter = ax.scatter([], [], color='#ff4d4d', s=120, edgecolors='white', linewidth=2, zorder=10)
    
    puntos_interes = [
        (0, float(valor_p0), f'P(0) ~= {float(valor_p0):.0f}'),
        (3, 400, 'P(3) = 400'),
        (10, 2000, 'P(10) = 2000')
    ]
    
    # Listas para gestionar líneas y textos animados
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
                
                # Animar proyección de líneas
                v_lines[i].set_alpha(0.8)
                v_lines[i].set_ydata([y_min, pi])
                h_lines[i].set_alpha(0.8)
                h_lines[i].set_xdata([0, ti])
                
                if label not in anotaciones_hechas:
                    txt = ax.text(ti + 0.4, pi + (y_max-y_min)*0.02, label, color='white', fontweight='bold',
                            fontsize=10, zorder=10, bbox=dict(facecolor='#1a1f26', alpha=1.0, edgecolor='#ff9f1c', pad=3))
                    texts.append(txt)
                    anotaciones_hechas.add(label)
        
        if visible_t:
            points_scatter.set_offsets(np.c_[visible_t, visible_p])
            
        return [line, points_scatter] + v_lines + h_lines + texts

    ani = FuncAnimation(fig, update, frames=len(t_vals), init_func=init, 
                        blit=True, interval=15, repeat=False)
    
    ax.grid(True, linestyle=':', alpha=0.2, color='#ffffff')
    ax.legend(loc='upper left', frameon=True, facecolor='#1a1f26', edgecolor='#9467bd')
    
    # Guardar la gráfica como imagen (captura del estado final)
    import os
    save_path = os.path.join(os.path.dirname(__file__), 'grafica.png')
    update(len(t_vals) - 1)
    plt.savefig(save_path, bbox_inches='tight', dpi=300, facecolor=fig.get_facecolor())
    print(f"\n[INFO] Gráfica guardada exitosamente en: {save_path}")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    resolver_ejercicio_4()
