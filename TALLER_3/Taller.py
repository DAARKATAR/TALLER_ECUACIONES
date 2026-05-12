"""
================================================================================
TALLER 3: ECUACIONES DIFERENCIALES LINEALES - CRECIMIENTO DE CIUDAD
================================================================================
Descripcion:
Este script resuelve el crecimiento de una ciudad donde la poblacion inicial 
es de 500 individuos y aumenta un 15% en 10 anos.

Reglas de Negocio:
1. Modelado mediante dP/dt = kP.
2. Resolucion simbolica con SymPy.
3. Visualizacion profesional con Matplotlib.
================================================================================
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

def resolver_ejercicio_3():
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
    # Paso 2. Resolver la ecuación diferencial
    # --------------------------------------------------------------------------
    P0_val = 500
    modelo_p0 = sp.Eq(P, P0_val * sp.exp(k * t))
    
    print("\nPaso 2. Resolver la ecuacion diferencial")
    print("Con condicion inicial P(0) = 500:")
    sp.pprint(modelo_p0)

    # --------------------------------------------------------------------------
    # Paso 3. Determinar la constante k
    # --------------------------------------------------------------------------
    # P(10) = 500 * 1.15 = 575
    p_10_target = 500 * 1.15
    ecuacion_k = sp.Eq(500 * sp.exp(k * 10), p_10_target)
    valor_k = sp.solve(ecuacion_k, k)[0]
    
    print("\nPaso 3. Determinar la constante k")
    print("En 10 anos aumenta 15% => P(10) = 575")
    print(f"k = ln(1.15)/10 ~= {valor_k.evalf():.6f}")

    # --------------------------------------------------------------------------
    # Paso 4. Escribir el modelo final
    # --------------------------------------------------------------------------
    modelo_final = 500 * sp.exp(valor_k * t)
    
    print("\nPaso 4. Escribir el modelo final")
    sp.pprint(sp.Eq(P, modelo_final))

    # --------------------------------------------------------------------------
    # Paso 5. Calcular la población en 30 años
    # --------------------------------------------------------------------------
    p_30 = modelo_final.subs(t, 30)
    
    print("\nPaso 5. Calcular la poblacion en 30 anos")
    print(f"P(30) = 500 * e^(30k)")
    print(f"P(30) ~= {p_30.evalf():.2f} individuos")

    # --------------------------------------------------------------------------
    # Paso 6. Calcular la rapidez de crecimiento en t = 30
    # --------------------------------------------------------------------------
    rapidez_30 = valor_k * p_30
    
    print("\nPaso 6. Calcular la rapidez de crecimiento en t = 30")
    print(f"dP/dt = k * P(30)")
    print(f"t = 30 => dP/dt ~= {rapidez_30.evalf():.2f} ind/ano")

    # --------------------------------------------------------------------------
    # Resultados Finales
    # --------------------------------------------------------------------------
    print("\n" + "="*50)
    print("RESULTADOS FINALES")
    print(f"* Poblacion Inicial: {P0_val}")
    print(f"* Poblacion en 30 anos: {p_30.evalf():.2f}")
    print(f"* Rapidez en t=30: {rapidez_30.evalf():.2f} ind/ano")
    print("="*50)

    # --------------------------------------------------------------------------
    # GRAFICACIÓN ANIMADA PREMIUM (DARK MODE)
    # --------------------------------------------------------------------------
    from matplotlib.animation import FuncAnimation
    from matplotlib.lines import Line2D

    t_vals = np.linspace(0, 40, 200)
    p_func = sp.lambdify(t, modelo_final, 'numpy')
    p_vals = p_func(t_vals)

    # Configuración de estilo oscuro
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
    fig.patch.set_facecolor('#0b0e14')
    ax.set_facecolor('#0b0e14')
    
    # Re-escalado
    y_min = float(P0_val) * 0.9
    y_max = float(p_30) * 1.1
    ax.set_xlim(0, 40)
    ax.set_ylim(y_min, y_max)
    
    ax.set_title('EVOLUCION DEMOGRAFICA ANIMADA', fontsize=18, fontweight='bold', color='#2ca02c', pad=30)
    ax.set_xlabel('Tiempo $t$ (años)', fontsize=12, color='#ffffff')
    ax.set_ylabel('Población $P$ (individuos)', fontsize=12, color='#ffffff')
    
    # Elementos visuales
    line, = ax.plot([], [], color='#2ca02c', linewidth=4, label='Curva de Crecimiento $P(t)$', zorder=4)
    points_scatter = ax.scatter([], [], color='#ff4d4d', s=120, edgecolors='white', linewidth=2, zorder=10)
    
    puntos_interes = [
        (0, float(P0_val), f'Inicio: {P0_val}'),
        (10, float(p_10_target), f'+15%: {p_10_target:.0f}'),
        (30, float(p_30), f'30 años: {float(p_30):.0f}')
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
                    txt = ax.text(ti + 0.6, pi + (y_max-y_min)*0.02, label, color='white', fontweight='bold',
                            fontsize=10, zorder=10, bbox=dict(facecolor='#1a1f26', alpha=1.0, edgecolor='#ff9f1c', pad=3))
                    texts.append(txt)
                    anotaciones_hechas.add(label)
        
        if visible_t:
            points_scatter.set_offsets(np.c_[visible_t, visible_p])
            
        return [line, points_scatter] + v_lines + h_lines + texts

    ani = FuncAnimation(fig, update, frames=len(t_vals), init_func=init, 
                        blit=True, interval=15, repeat=False)
    
    ax.grid(True, linestyle=':', alpha=0.2, color='#ffffff')
    ax.legend(loc='upper left', frameon=True, facecolor='#1a1f26', edgecolor='#2ca02c')
    
    # Guardar la gráfica como imagen (captura del estado final)
    import os
    save_path = os.path.join(os.path.dirname(__file__), 'grafica.png')
    update(len(t_vals) - 1)
    plt.savefig(save_path, bbox_inches='tight', dpi=300, facecolor=fig.get_facecolor())
    print(f"\n[INFO] Gráfica guardada exitosamente en: {save_path}")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    resolver_ejercicio_3()
