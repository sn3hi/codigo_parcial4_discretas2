import matplotlib.pyplot as plt

# Parámetros del sistema
P0 = 200
n_seasons = 20

# Parámetros por temporada
# Húmeda (Wet): n par (0, 2, 4...)
r_wet = 2.4
K_wet = 800

# Seca (Dry): n impar (1, 3, 5...)
r_dry = 1.6
K_dry = 500

# Listas para guardar la historia
population = [P0]
seasons = [] # Para guardar nombres de temporada
params_r = []
params_K = []

print(f"{'n':<5} | {'Temp.':<10} | {'P_n (Inicio)':<15} | {'r_n':<5} | {'K_n':<5} | {'P_{n+1} (Fin)':<15}")
print("-" * 70)

for n in range(n_seasons):
    # Determinar parámetros según paridad de n
    if n % 2 == 0:
        tipo = "Húmeda"
        r = r_wet
        K = K_wet
    else:
        tipo = "Seca"
        r = r_dry
        K = K_dry
    
    # Población actual
    Pn = population[-1]
    
    # Ecuación Logística Discreta
    # P_{n+1} = r * Pn * (1 - Pn/K)
    Pn_next = r * Pn * (1 - Pn / K)
    
    # Guardar datos para gráfica y tabla
    population.append(Pn_next)
    seasons.append(tipo)
    params_r.append(r)
    params_K.append(K)
    
    print(f"{n:<5} | {tipo:<10} | {Pn:<15.4f} | {r:<5} | {K:<5} | {Pn_next:<15.4f}")

# Graficar
plt.figure(figsize=(10, 6))
time_steps = range(n_seasons + 1)

# Dibujar líneas y puntos
plt.plot(time_steps, population, marker='o', linestyle='-', color='teal', label='Población')

# Marcar zonas de temporada (opcional para visualización)
for n in range(n_seasons):
    if n % 2 == 0: # Húmeda
        plt.axvspan(n, n+1, color='blue', alpha=0.1)
    else: # Seca
        plt.axvspan(n, n+1, color='orange', alpha=0.1)

plt.title('Dinámica Poblacional con Estacionalidad (Húmeda/Seca)')
plt.xlabel('Temporada (n)')
plt.ylabel('Población ($P_n$)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(range(0, 21, 2))
plt.show()