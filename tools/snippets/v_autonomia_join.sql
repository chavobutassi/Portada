      FROM stock s
      JOIN frentes f  ON f.id_frente = s.id_frente
      JOIN insumos i  ON i.id_insumo = s.id_insumo
      LEFT JOIN ventana v       ON v.id_frente = s.id_frente AND v.id_insumo = s.id_insumo
      LEFT JOIN dias_operados d ON d.id_frente = s.id_frente
      LEFT JOIN consumo_plan p  ON p.id_frente = s.id_frente AND p.id_insumo = s.id_insumo
     WHERE f.estado = 'Activo'
