# BOT04 — Registro de decisiones de arquitectura

Fecha de inicio: 2026-12-09.

## ADR-001 — Separación de motores
BOT04 se desarrolla en `BOT04/` y en rama propia `feat/bot04-rental-mvp`, derivada de `feat/bot03-mvp`. No se toca la rama de BOT03 ni se modifica su motor de venta. La rama separada permite revisión mediante PR y evita incorporar cambios de renta en la aplicación de venta.

## ADR-002 — Fuentes de comparables
Primera versión: importación CSV y captura manual revisada, con URL y fecha obligatorias para avisos externos. La conexión automática queda bloqueada hasta verificar autorización contractual y alcance de uso. La visibilidad pública de un anuncio no constituye licencia para recopilarlo, almacenarlo o redistribuirlo.

## ADR-003 — Mercado Libre / Portal Inmobiliario
La API de Mercado Libre está documentada para integraciones del ecosistema, pero sus términos restringen el uso del contenido y exigen actualización frecuente; además, ciertas estadísticas derivadas requieren autorización expresa. Antes de construir un índice, histórico o servicio de valorización basado en esos datos se requiere confirmación escrita de que el caso de uso está permitido. No asumir que una API oficial habilita cualquier explotación de sus datos.

## ADR-004 — Datos de mercado agregados
Aptologia publica datasets agregados bajo CC BY 4.0 según su documentación; pueden utilizarse como contexto/benchmark con atribución y respetando el alcance de la licencia, no como sustituto de anuncios individuales o contratos. TOCTOC InfoRenta y BMI DataMarket son candidatos prioritarios a cotización/demostración por su orientación a análisis de renta. Inciti es candidato de geointeligencia y mercado. No se conocen precios ni APIs públicas confirmadas para estos proveedores.

## ADR-005 — Geodatos
Se puede evaluar OpenStreetMap como fuente territorial, respetando atribución y licencias. Los servicios públicos Nominatim/Overpass no deben tratarse como backend comercial ilimitado; implementar proveedor intercambiable, caché y límites, y evaluar instancia propia o proveedor comercial antes de escalar.

## ADR-006 — Modelos
No entrenar ML inicialmente. Primero construir dataset limpio, reglas transparentes, métricas y backtesting por tipología/comuna. Modelos solo tras reunir volumen y calidad suficientes.
