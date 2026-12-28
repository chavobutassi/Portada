CREATE OR REPLACE VIEW v_disponibilidad_flota AS
SELECT fl.id_frente, f.nombre AS frente, fl.tipo,
       COUNT(*)                                                     AS total,
       COUNT(*) FILTER (WHERE fl.estado = 'Operativo')              AS operativos,
       COUNT(*) FILTER (WHERE fl.estado LIKE 'Mantenimiento%')      AS en_mantenimiento,
       COUNT(*) FILTER (WHERE fl.estado = 'Fuera de servicio')      AS fuera_servicio,
       ROUND(100.0 * COUNT(*) FILTER (WHERE fl.estado = 'Operativo') / COUNT(*), 1)
                                                                    AS disponibilidad_pct
  FROM flota fl
  JOIN frentes f ON f.id_frente = fl.id_frente
 GROUP BY fl.id_frente, f.nombre, fl.tipo;
