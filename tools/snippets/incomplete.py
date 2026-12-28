    meses = list(metric.index)
    descartar: list[str] = []
    i = len(meses) - 1
    while i >= ventana:
        ref = metric.iloc[i - ventana:i].median()
        if ref > 0 and metric.iloc[i] < umbral * ref:
            descartar.append(meses[i])
            i -= 1
        else:
            break
    if descartar:
        log.warning("  Meses incompletos descartados (carga parcial en la fuente): %s",
                    ", ".join(sorted(descartar)))
        df = df[~df["anio_mes"].isin(descartar)].reset_index(drop=True)
