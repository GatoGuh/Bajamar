# Bajamar: guía para seguir el proyecto

ARPG 3D para móvil de Jan (GitHub: GatoGuh), inspirado en Path of Exile 1/2 y Diablo 2, pero **original, no un clon**. Lee esto entero antes de tocar nada; no hace falta la conversación anterior.

## Cómo trabajar con Jan
- En español y breve: suele leer desde el móvil.
- Prefiere calidad y detalle a rapidez. Nada de aspecto genérico ni «de IA».
- Sé honesto con lo que no puedas comprobar (cómo suena, la fluidez en su Oppo Reno 10).
- Comprueba visualmente cada cambio gráfico con capturas antes de entregarlo.

## Decisiones de diseño
- Horizontal, apuntado asistido. Gemas libres más árbol común, 3 clases con ascendencias. Todo se consigue jugando, sin comercio.
- **Campaña pausada:** pocos enemigos, duros y con reacciones; nada de hordas que mueren de un golpe. De ~42 enemigos en la primera zona a ~65 en la última (`num` en `ACT`).
- **Endgame denso** y ampliable a propósito: modificadores, casillas vecinas, estrellas y Carnada suben la cantidad.
- **Botín escaso al principio:** en la zona 1, casi ningún raro y unas 3 sales; crece por zona (`rf`, `e0` en `sim.js drops`).
- Únicos que cambian cómo se juega. Armaduras con variantes visibles. La build tipo Flicker Strike es «Paso Hondo» y necesita varias piezas.
- Premisa actual (se va a revisar, ver Pendiente): el mar se cuela por unas grietas que llevan a otros mundos y el héroe va detrás. Los entornos deben ser variados; el fondo marino es solo una parte.
- Campaña: cala, pecios, jardin (jefe serafin), salinas (cangreja), ceniza, cosmos (rape).

## Estructura
`site/` es el juego completo, sin compilación (módulos ES). `tools/` son generadores y pruebas.

| Archivo (`site/src`) | Qué hace |
|---|---|
| `data.js` | Todo el contenido y los números: clases, habilidades, objetos, enemigos, jefes, biomas, campaña, endgame |
| `sim.js` | Combate y reglas, sin dibujo; emite eventos en `w.ev`. `rhythm()` fija el ritmo, `drops()` el botín |
| `stats.js`, `items.js` | Cálculo de estadísticas; generación y crafteo de objetos |
| `world.js` | Terreno por salas con campo de distancias; garantiza que todo esté conectado |
| `render.js` | Escena, cámara, eventos a efectos y sonido, calidad automática |
| `env.js` | Aspecto de cada bioma (`LOOK`), decorados (`DECO`), suelo, agua, lava, vacío |
| `hero.js`, `anim.js`, `body.js` | Héroe, armaduras y armas; animación por clips |
| `mobs.js` | Modelos de enemigos y jefes; `SKEL` son los que usan esqueleto en GPU |
| `mat.js`, `geo.js` | Material común y constructor de geometría. Brillo -1/-2/-3 = lava/estrellas/oro |
| `fx.js`, `trail.js` | Partículas; `Ground` pinta grietas, sangre y avisos en una textura que lee el suelo |
| `audio.js` | Banco de sonidos, ambiente y música |
| `main.js`, `ui.js`, `menu.js`, `icons.js` | Bucle, controles, HUD, paneles y menú |
| `save.js` | Partida en `localStorage`; se guarda al subir de nivel, al terminar zona, al cambiar equipo, al salir y cada 15 s; se exporta e importa con un código en Ajustes |

`data/`: `m0`–`m13` materiales (`tools/mats.py`), `m14`–`m20` suelos (`tools/grounds.py`), `bodies.bin`, `anims.bin` (`tools/anim.py`), `sfx.mp3/json` (`tools/sfx.py`).

## Añadir cosas
- **Bioma:** entrada en `LOOK` (env.js) y en `BIOMES` (data.js), color en `BC` (ui.js) y en la lista de `makeSonda` (items.js).
- **Enemigo:** `MOBS` (data.js), `MODEL` y, si es humanoide o gólem, `SKEL` (mobs.js); voz y sangre en render.js.
- **Efecto en el suelo:** `md: 1` con `y < .25` y ya sigue el relieve.

## Pruebas (clona en `/home/claude/bajamar`: las herramientas usan esa ruta)
Sin instalar nada: `node tools/prog0.mjs` (campaña con las 3 clases), `prog.mjs` (hasta el endgame), `balance.mjs`, `random.mjs`, `pace.mjs` (enemigos por zona), `loot.mjs` (botín), `conn.mjs` (mapas conectados), `nan.mjs`.
Con Playwright y Chromium, desde `tools/` (crea antes `tools/out`): `touch2.py` (recorrido táctil completo), `bio.py cala,jardin` (biomas), `dec.py` (suelo y HUD a 660×360), `boss.py`, `perf.py`; `ct.py` junta las capturas en `/tmp/c.png`.
Los generadores de cuerpos, animaciones y sonidos necesitan las fuentes en `/home/claude/dl` (no incluidas, ver CREDITOS.md); solo hacen falta para regenerar esos datos.

Cuidados: el móvil de Jan muestra el juego a unos 660×360. El cuello de botella es la gráfica, no la lógica (menos de 1 ms). Evita más luces, más pasadas y animaciones CSS con `filter`.

## Despliegue
Vercel publica `site/` con cada cambio en `main` y antes ejecuta `tools/pwa.mjs`, que apunta en `sw.js` la huella de cada archivo. Requisito de Jan: **jugar sin internet**; la red solo se usa para actualizar. El juego instalado se sirve siempre desde el dispositivo, baja en segundo plano solo lo que cambió y aplica la versión nueva al volver a abrirlo. No añadas recursos externos (CDN, fuentes web). Prueba: `tools/off.py`.

## Pendiente
1. **Cambiar la ambientación de base (lo primero).** A Jan no le gusta la temática de buzo y quiere algo **más clásico del género** (ARPG de fantasía oscura al estilo de Diablo 2 y Path of Exile, pero original). Antes de rehacer modelos, proponle 2 o 3 direcciones cortas y que elija.
   - **Se conserva:** combate, ritmo, balance, sistemas (salvo el punto 2), animaciones y la variedad de mundos (playa, jardines flotantes, lava, espacio), que pidió él.
   - **Hay que revisar:** aspecto de clases, armaduras, armas y únicos (`hero.js`); nombres y textos de clases, habilidades, objetos, vestigios, enemigos y jefes (`data.js`); vocabulario de sistemas: aliento, espuma, presión, sondas, brazas, sales, carta náutica y faro (`data.js`, `ui.js`, `main.js`); enemigos ahogados y marinos (`mobs.js`); menú, logo, iconos e interfaz (`menu.js`, `site/ui`, `tools/uiart.py`, `tools/icons.py`); premisa de la campaña y, si no encaja, el nombre Bajamar.
   - Cambia los textos visibles, pero mantén los identificadores internos (`rompe`, `pecios`, `carnada`...) para no romper las partidas guardadas.
2. **Quitar los elementos roguelike (confirmado por Jan).** Regla general: lo único aleatorio son **el botín y los mapas**. Nada de elegir entre opciones al azar ni mejoras que cambian en cada partida. Fuera:
   - Ventana «Una habilidad / un apoyo vuelve a ti» (1 de 3 al azar): `memory()` y `next()` en `ui.js`, `h.pend` en `sim.js` y `main.js`, botón «Memoria» del HUD.
   - Límite de 3 intentos por zona: `lives` en `sim.js`, `died()` en `main.js`.
   - Santuarios (`shrine` en `sim.js populate()/useObj()`, `render.js`, `env.js`, avisos en `main.js`): no entendía por qué había tantos ni por qué salían en todas las zonas.
   - Borrado de la carta tras el jefe final y elección de 1 de 3 estrellas: `starPick()`, `starP`, `STARS`.

   **En su lugar, mejoras permanentes ganadas con misiones secundarias:** recompensa fija, concreta y visible antes de hacerla, por ejemplo resistencia al fuego permanente o algo de vida.
   - Propuesta sin confirmar: una o dos misiones secundarias por zona, repartidas por los actos; habilidades y apoyos por nivel, recompensa fija de zona o comprados a la vendedora, además del botín; al morir en campaña, volver a la entrada sin límite; el progreso del endgame se conserva siempre.
   - Partidas guardadas: convierte `h.pend` y `h.stars` en algo equivalente, no los pierdas. La estrella que daba +20% de enemigos en mapas debe seguir existiendo en otra parte del endgame (Jan quiere poder aumentar la densidad).
3. **Campaña por actos, estilo clásico (confirmado por Jan).** Sustituye a la lista actual de 6 zonas sueltas (`ACT` en `data.js`, faro como único centro). Cada acto tiene su pueblo, varias zonas conectadas entre sí, misiones y un jefe al final. Diséñala junto con la nueva ambientación (punto 1) y las misiones secundarias (punto 2).
   - Cada acto debería ser un mundo distinto, para mantener la variedad de entornos que pidió. Los biomas y jefes ya hechos se reutilizan.
   - Se mantiene la subida suave de enemigos y el botín escaso al principio.
   - Sin decidir, propónselo: número de actos, zonas por acto, si se viaja andando entre zonas o con puntos de viaje, y si los enemigos reaparecen. Conviene entregar primero un acto completo y pulido.
   - Partidas guardadas: `h.zone` y `h.done` usan los ids `z1`–`z6`; hay que convertirlos.
4. **Dragones**, como una actividad más del endgame y no la principal (inspiración: Hypixel SkyBlock). Ojos de varios tipos que caen en mapas; altar en zona propia; los ojos que pones deciden qué dragón es más probable y, cuantos más, más duro y mejor botín; un set de armadura por dragón con aspecto coherente y bonus; armas y objetos útiles; escamas para fabricar la pieza que falte.
5. Más actividades de endgame y clases.
6. Pulir según lo que diga Jan de sonido, fluidez y dificultad.
