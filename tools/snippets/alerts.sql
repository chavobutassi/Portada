SELECT frente, insumo,
       ROUND(dias_autonomia, 1) AS dias,
       semaforo
  FROM v_autonomia
 WHERE dias_autonomia < 2
 ORDER BY dias_autonomia;
