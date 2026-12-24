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
- Premisa: el mar se cuela por unas grietas que llevan a otros mundos y el héroe va detrás. Los entornos deben ser variados; el fondo marino es solo una parte.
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
| `save.js` | Partida en `localStorage`; se exporta e importa con un código en Ajustes |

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
Vercel publica `site/` con cada cambio en `main`. `sw.js` busca primero en la red, así que la aplicación instalada se actualiza al abrirla con conexión.

## Pendiente
1. **Dragones**, como una actividad más del endgame y no la principal (inspiración: Hypixel SkyBlock). Ojos de varios tipos que caen en mapas; altar en zona propia; los ojos que pones deciden qué dragón es más probable y, cuantos más, más duro y mejor botín; un set de armadura por dragón con aspecto coherente y bonus; armas y objetos útiles; escamas para fabricar la pieza que falte.
2. Más actividades de endgame, clases y actos.
3. Pulir según lo que diga Jan de sonido, fluidez y dificultad.
