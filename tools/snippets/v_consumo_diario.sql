CREATE OR REPLACE VIEW v_consumo_diario AS
SELECT id_frente, id_insumo, fecha,
       SUM(cantidad)            AS cantidad,
       SUM(COALESCE(etapas,0))  AS etapas
  FROM consumos
 GROUP BY id_frente, id_insumo, fecha;
