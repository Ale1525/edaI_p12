def fibonacci_bottom_up(numero):
    # Tabla con los casos base ya resueltos
    f_parciales = [0, 1, 1]
    while len(f_parciales) < numero:
        f_parciales.append(
            f_parciales[-1] + f_parciales[-2]
        )
        print(f_parciales)
    return f_parciales[numero - 1]