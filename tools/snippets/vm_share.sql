SELECT empresa_grupo AS empresa,
  ROUND(SUM(petroleo_m3) / 1e6, 2) AS mm_m3,
  ROUND(100 * SUM(petroleo_m3)
    / SUM(SUM(petroleo_m3)) OVER (), 1) AS pct
FROM produccion_mensual
WHERE anio = 2025
GROUP BY empresa_grupo
ORDER BY mm_m3 DESC
LIMIT 5;
