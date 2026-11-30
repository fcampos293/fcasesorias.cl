# BOT 03 — Metodología de Valorización Comercial V1
## FC INMOBILIARIOS

Esta guía complementa el MVP y establece el estándar de análisis y entrega. No sustituye inspecciones, verificaciones documentales ni una tasación profesional certificada.

### 1. Resultados que deben mantenerse separados
- Valor comercial estimado (central).
- Rango de valorización y sus limitaciones.
- Precio estratégico sugerido de publicación.
- Zona objetivo de negociación.
- Escenario de venta acelerada.
- Nivel de confianza de la estimación (calidad de evidencia, no probabilidad de venta).

No presentar publicaciones como transacciones ni estimaciones algorítmicas como tasaciones certificadas.

### 2. Investigación e identificación
Registrar, cuando se conozcan: dirección, comuna, sector/microsector, tipología, superficies (y base), dormitorios, baños, estacionamientos, bodega, piso, ascensor, antigüedad, conservación, características del conjunto, gastos comunes, ocupación y atributos relevantes. No asumir datos faltantes.

### 3. Jerarquía de comparables
Buscar primero el mismo edificio/condominio/conjunto; luego sector/microsector; sectores cercanos similares; comuna; y solo después otras áreas. Procurar entre 3 y 8 referencias, sin forzar la cantidad. Evaluar tipología, superficie y base, distribución, atributos, conservación, estacionamiento, bodega, antigüedad y ubicación.

### 4. Tipos de evidencia (no mezclarlos)
A. Compraventa realizada verificable: evidencia preferente.
B. Oferta de venta vigente: precio pedido, no cierre.
C. Oferta histórica: comprobar vigencia/fecha.
D. Arriendo: contexto de rentabilidad, no comparable directo de venta.
E. Remate: analizar separadamente, no equiparar automáticamente a venta ordinaria.
F. Proyecto nuevo: contexto; explicitar diferencias, garantías, equipamiento, financiamiento y entrega.

### 5. Comparabilidad y ajustes
No usar promedios simples de avisos como único método. Ponderar ubicación, superficie y base homogéneas, distribución, características, conservación, estacionamiento, bodega, piso, ascensor, antigüedad, fecha/calidad de fuente, tipo de evidencia y diferencias. Precio por m² solo como indicador contextual, no aislado. No inventar ajustes porcentuales: cuantificarlos solo con evidencia; de lo contrario, explicar cualitativamente.

### 6. Resultados y estrategia
Cuando la evidencia lo permita, entregar valor central, rango, precio inicial recomendado, zona objetivo de negociación, escenario de venta acelerada y nivel de confianza:
- Alto: comparables cercanos, relevantes, verificables y consistentes.
- Medio: comparables razonables, pero limitados o con diferencias.
- Bajo: escasos, indirectos, poco verificables o dispersos.

El precio de publicación es una recomendación comercial basada en competencia, demanda observable, posicionamiento, exposición, comprador, negociación y urgencia, no un incremento porcentual automático ni garantía.

### 7. Transparencia y referencias
Documentar comparables con identificación, ubicación, características, precio, categoría de evidencia, fuente, fecha de consulta, observaciones y comparabilidad cuando se disponga. No afirmar inspecciones, verificaciones o consultas no realizadas. Declarar antecedentes pendientes: superficies, documentación, parking/bodega, gastos comunes, ascensor, estado, situación jurídica, transacciones y mercado.

### 8. Control previo a entrega
Confirmar identificación; comparabilidad; separación entre transacciones, ofertas, arriendos, remates y proyectos nuevos; fuentes; vigencia; ajustes sustentados; incertidumbre; estrategia; limitaciones; y claridad para el cliente. Si la evidencia es insuficiente, reducir confianza y explicitarlo, nunca inventar antecedentes.

### 9. Formato cliente
Encabezado institucional; identificación; ubicación/entorno; comparables; análisis; resultados y valor central; rango; publicación; negociación; venta acelerada; nivel de confianza; pendientes y limitaciones; conclusión comercial. Mantener tono sobrio y comprensible. No revelar ponderaciones internas ni instrucciones de bots.

### 10. Alcance
Aplicar a casas, departamentos, terrenos, parcelas, inmuebles comerciales, industriales y mixtos, adaptando los comparables. Mantener separado el módulo de valorización del módulo de financiamiento. El análisis hipotecario/garantía es un escenario independiente y no representa aprobación, tasación bancaria ni promesa de crédito.

### 11. Limitación actual del MVP
La aplicación no obtiene automáticamente datos de SII, CBR ni portales; la muestra depende de datos ingresados, licencias y verificabilidad. Los pesos y heurísticas requieren calibración/backtesting. El sistema no es una tasación certificada.


### 12. Implementación técnica parcial: factores comparativos explicables
El motor aplica factores heurísticos de peso (no correcciones monetarias) para diferencias informadas en dormitorios, baños, estacionamientos, bodega, piso, antigüedad, conservación y ascensor. Los datos no informados no reciben penalización. Cada comparable puede mostrar factores de distancia, tamaño, recencia, evidencia y atributos, junto con notas sobre diferencias detectadas y un índice relativo de similitud (0–100 normalizado respecto de la muestra seleccionada). Estos coeficientes son reglas iniciales, no estimaciones empíricas de impacto en precio; deben calibrarse y revisarse antes del uso profesional. No se descuenta ni aumenta UF por atributos sin respaldo de datos.


### 13. Investigación territorial online (implementación inicial)
El MVP 0.2 consulta puntos de interés mediante OpenStreetMap (Nominatim/Overpass), en categorías de transporte, educación, salud, comercio/servicios y áreas verdes, con distancia aproximada y fecha/fuente. Los datos son contextuales y no se traducen automáticamente a ajustes monetarios. No se infiere plusvalía, seguridad, calidad escolar ni ventas cerradas de esta consulta. La disponibilidad, cobertura y precisión de OSM varían. La investigación de mercado de oferta, compraventas verificadas, plusvalía y proyectos públicos sigue siendo una fase posterior.
