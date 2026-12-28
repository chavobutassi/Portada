CREATE OR REPLACE VIEW v_autonomia AS
WITH ventana AS (
    SELECT id_frente, id_insumo, SUM(cantidad) AS total_7d
      FROM v_consumo_diario
     WHERE fecha BETWEEN current_date - 7 AND current_date - 1
     GROUP BY id_frente, id_insumo
), dias_operados AS (
    SELECT id_frente, COUNT(DISTINCT fecha) AS dias
      FROM consumos
     WHERE fecha BETWEEN current_date - 7 AND current_date - 1
     GROUP BY id_frente
