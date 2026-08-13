
def calcular_intersecoes(x_esquerda, x_direita, y_inferior, y_superior, x1, y1, x2, y2):

    delta_x = x2 - x1
    delta_y = y2 - y1

    x_min_reta, x_max_reta = min(x1, x2), max(x1, x2)
    y_min_reta, y_max_reta = min(y1, y2), max(y1, y2)

    pontos = []
    coincide = False

    def registrar(x, y):
        ponto = (round(x, 2), round(y, 2))
        if ponto not in [(p["x"], p["y"]) for p in pontos]:
            pontos.append({"x": ponto[0], "y": ponto[1]})

    # reta vertical
    if delta_x == 0:
        if x1 == x_esquerda or x1 == x_direita:
            coincide = True
            y_ini = max(y_min_reta, y_inferior)
            y_fim = min(y_max_reta, y_superior)
            if y_ini <= y_fim:
                registrar(x1, y_ini)
                registrar(x1, y_fim)
        else:
            if x_esquerda <= x1 <= x_direita:
                if y_min_reta <= y_inferior <= y_max_reta:
                    registrar(x1, y_inferior)
                if y_min_reta <= y_superior <= y_max_reta:
                    registrar(x1, y_superior)

    # reta horizontal
    elif delta_y == 0:
        if y1 == y_inferior or y1 == y_superior:
            coincide = True
            x_ini = max(x_min_reta, x_esquerda)
            x_fim = min(x_max_reta, x_direita)
            if x_ini <= x_fim:
                registrar(x_ini, y1)
                registrar(x_fim, y1)
        else:
            if y_inferior <= y1 <= y_superior:
                if x_min_reta <= x_esquerda <= x_max_reta:
                    registrar(x_esquerda, y1)
                if x_min_reta <= x_direita <= x_max_reta:
                    registrar(x_direita, y1)

    # reta inclinada
    else:
        a = delta_y / delta_x
        b = y1 - a * x1

        y_enc = a * x_esquerda + b
        if (x_min_reta <= x_esquerda <= x_max_reta) and (y_inferior <= y_enc <= y_superior):
            registrar(x_esquerda, y_enc)

        y_enc = a * x_direita + b
        if (x_min_reta <= x_direita <= x_max_reta) and (y_inferior <= y_enc <= y_superior):
            registrar(x_direita, y_enc)

        x_enc = (y_inferior - b) / a
        if (y_min_reta <= y_inferior <= y_max_reta) and (x_esquerda <= x_enc <= x_direita):
            registrar(x_enc, y_inferior)

        x_enc = (y_superior - b) / a
        if (y_min_reta <= y_superior <= y_max_reta) and (x_esquerda <= x_enc <= x_direita):
            registrar(x_enc, y_superior)

    return {"coincide": coincide, "pontos": pontos}