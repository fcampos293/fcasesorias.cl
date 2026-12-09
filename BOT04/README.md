# BOT04 — Inteligencia, Tasación y Valorización de Arriendos
FC INMOBILIARIOS · FCASESORÍAS

## Propósito
BOT04 es una aplicación independiente para estimar rentas residenciales y comerciales, evaluar ofertas de arriendo, investigar comparables, analizar contexto territorial y calcular rentabilidad. No es una extensión del motor de venta BOT03.

## Separación con BOT03
- BOT03 conserva sus módulos, metodología, datos y resultados de venta.
- BOT04 tendrá namespace, motor, clasificación de evidencia, interfaz, pruebas e informes propios.
- Se permite reutilizar infraestructura transversal (despliegue, utilidades geográficas, configuración y componentes de UI) únicamente después de verificar compatibilidad.
- No se importará ni se modificará el motor de valorización de venta de BOT03.

## MVP propuesto
1. Valorización de arriendo residencial (departamento y casa) con comparables cargados mediante CSV o ingresados manualmente.
2. Búsqueda de comparables desde fuentes autorizadas cuando exista acceso documentado; hasta entonces, los enlaces se incorporan como evidencia revisada por el operador.
3. Comparación por edificio/conjunto, microsector y radios progresivos de 500 m, 1 km y 2 km.
4. Estadísticos robustos: mediana, percentiles, dispersión y CLP/m²; separación entre avisos activos, históricos y contratos efectivos.
5. Recomendación comercial explicable: rango, precio de publicación y objetivo de negociación, con confianza ligada a muestra, vigencia y verificabilidad.
6. Rentabilidad bruta y neta con costos declarados, y escenarios de vacancia explícitamente hipotéticos.
7. Informe exportable y trazabilidad de fuentes/fechas.

## Arquitectura
- `BOT04/app.py`: interfaz Streamlit propia.
- `BOT04/rental_valuation_engine.py`: selección y ponderación de comparables de arriendo.
- `BOT04/rental_evidence_classifier.py`: clasificación de avisos y rentas efectivas.
- `BOT04/rental_comparables.py`: normalización, deduplicación y selección.
- `BOT04/rental_data_sources.py`: adaptadores de fuentes autorizadas/importación.
- `BOT04/territory_research.py`: adaptador territorial independiente inicialmente; eventual extracción de utilidades compartidas tras revisión.
- `BOT04/rental_financials.py`: rentabilidad y escenarios.
- `BOT04/rental_reports.py`: informes.
- `BOT04/database.py`: persistencia futura PostgreSQL/PostGIS.
- `BOT04/tests/`: pruebas unitarias y de integración.

## Decisiones técnicas iniciales
- Mantener Streamlit para el primer MVP, en línea con el prototipo existente.
- Diseñar el motor como funciones Python puras, con datos tabulares normalizados y pruebas reproducibles.
- No entrenar modelos predictivos hasta reunir muestra histórica suficiente y contratos cerrados verificables.
- No utilizar pesos monetarios por estacionamiento, bodega, terraza, piso u otros atributos sin evidencia empírica calibrada.
- No considerar que el precio publicado equivale al precio pactado.
- No persistir información personal innecesaria.
- La aplicación debe funcionar sin conectores externos, mediante carga de datos con fuente, URL y fecha.

## Fuentes y licencias
Cada adaptador deberá documentar: titular, endpoint/canal, campos, cobertura, frecuencia, licencia/contrato, límites de uso, retención permitida y fecha de revisión. Ninguna fuente se habilitará para producción solo por ser visible públicamente.

## Estado
- [x] Identidad y separación funcional definidas.
- [x] Repositorio y rama BOT03 auditados parcialmente.
- [x] Rama aislada BOT04 creada desde `feat/bot03-mvp`.
- [ ] Motor y pruebas iniciales.
- [ ] Interfaz MVP.
- [ ] Fuentes autorizadas y conectores.
- [ ] Persistencia y despliegue.
- [ ] Backtesting y validación profesional.

Este documento describe arquitectura y alcance; no afirma que los módulos pendientes estén implementados ni validados.
