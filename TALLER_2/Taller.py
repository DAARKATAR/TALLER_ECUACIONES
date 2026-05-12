"""
================================================================================
TALLER 2: ECUACIONES DIFERENCIALES LINEALES - MODELOS DE CRECIMIENTO
================================================================================
Descripcion:
Este script resuelve el problema de crecimiento poblacional donde se conoce 
que la poblacion es de 10,000 individuos despues de 3 anos, y se sabe que 
la poblacion se duplica cada 5 anos.

Reglas de Negocio:
1. Modelado mediante dP/dt = kP.
2. Resolucion simbolica con SymPy.
3. Visualizacion profesional con Matplotlib.
================================================================================
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

def resolver_ejercicio_2():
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
    P0 = sp.symbols('P0', real=True, positive=True)
    sol_general = sp.Eq(P, P0 * sp.exp(k * t))
    
    print("\nPaso 2. Resolver la ecuacion diferencial")
    print("La solucion general es:")
    sp.pprint(sol_general)

    # --------------------------------------------------------------------------
    # Paso 3. Usar la condición de duplicación
    # --------------------------------------------------------------------------
    # P(5) = 2*P0 => exp(5k) = 2
    valor_k = sp.ln(2) / 5
    
    print("\nPaso 3. Usar la condicion de duplicacion")
    print("Como P(5) = 2P0, entonces:")
    print(f"k = ln(2)/5 ~= {valor_k.evalf():.6f}")

    # --------------------------------------------------------------------------
    # Paso 4. Determinar la población inicial P0
    # --------------------------------------------------------------------------
    # P(3) = 10000
    ecuacion_p0 = sp.Eq(P0 * sp.exp(valor_k * 3), 10000)
    valor_p0 = sp.solve(ecuacion_p0, P0)[0]
    
    print("\nPaso 4. Determinar la poblacion inicial P0")
    print(f"P(3) = 10000 => P0 = 10000 / e^(3k)")
    print(f"P0 ~= {valor_p0.evalf():.2f}")

    # --------------------------------------------------------------------------
    # Paso 5. Calcular la población en 10 años
    # --------------------------------------------------------------------------
    modelo_final = (P0 * sp.exp(k * t)).subs({P0: valor_p0, k: valor_k})
    p_10 = modelo_final.subs(t, 10)
    
    print("\nPaso 5. Calcular la poblacion en 10 anos")
    print(f"P(10) = {valor_p0.evalf():.2f} * e^(10k)")
    print(f"P(10) ~= {p_10.evalf():.2f} individuos")

    # --------------------------------------------------------------------------
    # Paso 6. Calcular la rapidez de crecimiento en t = 10
    # --------------------------------------------------------------------------
    rapidez_10 = valor_k * p_10
    
    print("\nPaso 6. Calcular la rapidez de crecimiento en t = 10")
    print(f"dP/dt = k * P(10)")
    print(f"t = 10 => dP/dt ~= {rapidez_10.evalf():.2f} ind/ano")

    # --------------------------------------------------------------------------
    # Resultados Finales
    # --------------------------------------------------------------------------
    print("\n" + "="*50)
    print("RESULTADOS FINALES")
    print(f"* Poblacion Inicial (P0): {valor_p0.evalf():.2f}")
    print(f"* Poblacion en 10 anos: {p_10.evalf():.2f}")
    print(f"* Rapidez en t=10: {rapidez_10.evalf():.2f} ind/ano")
    print("="*50)

    # --------------------------------------------------------------------------
    # GRAFICACIÓN ANIMADA PREMIUM (DARK MODE)
    # --------------------------------------------------------------------------
    from matplotlib.animation import FuncAnimation
    from matplotlib.lines import Line2D

    t_vals = np.linspace(0, 15, 200)
    p_func = sp.lambdify(t, modelo_final, 'numpy')
    p_vals = p_func(t_vals)

    # Configuración de estilo oscuro
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
    fig.patch.set_facecolor('#0b0e14')
    ax.set_facecolor('#0b0e14')
    
    # Re-escalado: Empezar desde un punto cercano al inicial
    y_min = float(valor_p0) * 0.9
    y_max = float(p_10) * 1.1
    ax.set_xlim(0, 15)
    ax.set_ylim(y_min, y_max)
    
    ax.set_title('DINAMICA DE CRECIMIENTO POBLACIONAL', fontsize=18, fontweight='bold', color='#00d4ff', pad=30)
    ax.set_xlabel('Tiempo $t$ (años)', fontsize=12, color='#ffffff')
    ax.set_ylabel('Población $P$ (individuos)', fontsize=12, color='#ffffff')
    
    # Elementos visuales
    line, = ax.plot([], [], color='#00d4ff', linewidth=4, label='Curva de Crecimiento $P(t)$', zorder=4)
    points_scatter = ax.scatter([], [], color='#ff4d4d', s=120, edgecolors='white', linewidth=2, zorder=10)
    
    puntos_interes = [
        (0, float(valor_p0), f'P0 ~= {float(valor_p0):.0f}'),
        (3, 10000, 'P(3) = 10000'),
        (10, float(p_10), f'P(10) ~= {float(p_10):.0f}')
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
        current_p = p_vals[frame]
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
    ax.legend(loc='upper left', frameon=True, facecolor='#1a1f26', edgecolor='#00d4ff')
    
    # Guardar la gráfica como imagen (captura del estado final)
    import os
    save_path = os.path.join(os.path.dirname(__file__), 'grafica.png')
    update(len(t_vals) - 1)
    plt.savefig(save_path, bbox_inches='tight', dpi=300, facecolor=fig.get_facecolor())
    print(f"\n[INFO] Gráfica guardada exitosamente en: {save_path}")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    resolver_ejercicio_2()
