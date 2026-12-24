# Diezmo (repositorio Bajamar): guía para seguir el proyecto

ARPG 3D para móvil de Jan (GitHub: GatoGuh), fantasía oscura inspirada en Path of Exile 1/2 y Diablo 2, pero **original, no un clon**. Lee esto entero antes de tocar nada; no hace falta la conversación anterior.

## Cómo trabajar con Jan
- En español y breve: suele leer desde el móvil.
- Prefiere calidad y detalle a rapidez. Nada de aspecto genérico ni «de IA».
- Sé honesto con lo que no puedas comprobar (cómo suena, la fluidez en su Oppo Reno 10).
- Comprueba visualmente cada cambio gráfico con capturas antes de entregarlo.

## Referencias visuales
Capturas reales de Path of Exile 2, Diablo 2 Resurrected y Titan Quest 2, solo para composición (bordes con altura, suelo cubierto, obstáculos, luz por zonas). **Nunca imágenes generadas con IA** (Jan lo pidió).

## Premisa (elegida por Jan entre tres propuestas)
Hace cien años el rey compró un siglo sin muerte. Ha vencido el plazo y los Recaudadores cobran la deuda llevándose cosas enteras: el verano, el cielo, la noche. Por eso cada acto es un mundo distinto. Tono seco, de contrato y lacre: pergamino, cera roja, hierro y cuero. Nada marino salvo el acto 2.
- **Clases:** Verdugo (mandoble), Montera (jabalinas), Bruja del Candil.
- **Vocabulario visible → identificador interno (no lo cambies, rompe partidas):** Voluntad=`breath/br`, Ímpetu=`foam`, Deuda=`pres`, amparo=`shield/nacar`, lacres=`salts`, contratos=`sondas`, Catastro/fincas=`chart/hex`, Recargo=`bait/carnada`, vestigios Zarza/Luna/Maldito=`coral/nacar/abisal`, El Alguacil=`almirante`, El Acreedor=`rape`.

## Decisiones de diseño
- Horizontal, apuntado asistido. Gemas libres más árbol común, 3 clases con juramentos (ascendencias). Todo se consigue jugando, sin comercio.
- **Sin elementos roguelike:** lo único aleatorio son el botín y los mapas. Habilidades y apoyos llegan por nivel en orden fijo (`LEARN`), por zona, de Urraca o del botín. Se muere sin límite; se vuelve a la entrada.
- **Campaña:** 4 actos × 3 zonas, cada acto con pueblo, dos misiones secundarias y jefe. Se camina de zona a zona; hito de viaje en cada una y portal al pueblo. Los enemigos vuelven al entrar de nuevo desde el pueblo, no al usar el portal.
  - I Horca Vieja: páramo, barbechos, camposanto (El Alguacil). II Puerto Tregua: playa, quillas, salina (Reina Cangreja). III El Claustro: escalinata, osario, jardín alto (Serafín). IV La Fragua Fría: hornos, bóvedas, firmamento (El Acreedor).
- **Misiones secundarias:** recompensa fija, permanente y visible antes de hacerlas (`QUESTS` en `story.js`).
- **Campaña pausada:** pocos enemigos, duros y con reacciones. De ~40 por zona al principio a ~65 al final (`num` en `ACT`).
- **Endgame denso** y ampliable a propósito: cláusulas, fincas vecinas, privilegios permanentes (`STARS`) y Recargo suben la cantidad.
- **Botín escaso al principio** (`rf`, `e0` en `sim.js drops`).
- Únicos que cambian cómo se juega. Armaduras con variantes visibles. La build tipo Flicker Strike es «Paso Hondo» y necesita varias piezas.
- **Sin avisos en el suelo ni aros (lo pidió Jan, rompen la inmersión):** nada de círculos, conos o líneas para los ataques enemigos, ni aros en élites, misiones o héroe. El ataque se lee en el cuerpo: preparación rápida, pausa y golpe seco (`seq` en mobs.js) y un destello del arma. Lo que golpea lejos del enemigo tiene una causa visible (`presagio` en render.js: algo que cae con su sombra, tierra que se mueve, estática, escarcha). Las élites se reconocen por lo que le pasa a su cuerpo (`senas`). Un ataque nuevo necesita su señal en el mundo, no un dibujo.
- **Pantalla discreta** por defecto (`opt.num` 0): sin números, nombres ni barras; el HUD se atenúa en calma (`#hud.calma`) y en pelea se quita lo que no sirve para pelear.
- **Efectos de materia, no de geometría:** `fuego`, `hielo`, `rayo`, `tierra`, `dust` y `chunks` en fx.js. Evita anillos y formas limpias.
- **Interfaz:** hojas de pergamino con tinta, capitulares rojas, lacre para lo principal y cuero cosido para lo secundario; HUD de hierro: vida y Voluntad son dos ampollas colgadas de una balanza, una agarrada por una mano de hueso y otra por un guantelete; se esculpen con el constructor del juego (`tools/consola.js`, se lanza con `consola.py`) y el líquido se dibuja en `orb` (main.js). Textos sobre pergamino siempre en tinta (`--ti`, `--ti2`, `--rub`), nunca en crema.

## Estructura
`site/` es el juego completo, sin compilación (módulos ES). `tools/` son generadores y pruebas.

| Archivo (`site/src`) | Qué hace |
|---|---|
| `story.js` | Actos, zonas, pueblos, personajes, misiones, orden de aprendizaje y conversión de partidas viejas (`migrate`) |
| `data.js` | El resto del contenido y los números: clases, habilidades, objetos, enemigos, jefes, biomas, endgame |
| `sim.js` | Combate y reglas, sin dibujo; emite eventos en `w.ev`. `rhythm()` fija el ritmo, `drops()` el botín |
| `stats.js`, `items.js` | Cálculo de estadísticas; generación y crafteo de objetos |
| `world.js` | Terreno por salas con campo de distancias; garantiza que todo esté conectado |
| `render.js` | Escena, cámara, eventos a efectos y sonido, calidad automática |
| `env.js` | Aspecto de cada bioma (`LOOK`), decorados (`DECO`), suelo, agua, lava, vacío |
| `deco.js` | Decorados de tierra firme, piezas de misión (`q_x` y su versión usada `q_x_`), pueblos (`TOWNS`) y composiciones por sala (`SCENES`) |
| `relieve.js` | Lo que cierra cada zona (riscos, verjas, trigo, cascos…), piezas de centro, cubierta del suelo y su reparto (`CIERRE`) |
| `hero.js`, `anim.js`, `body.js` | Héroe, armaduras y armas; animación por clips |
| `mobs.js`, `mobs2.js` | Modelos de enemigos, jefes y personajes (los de Diezmo, en `mobs2.js`); `SKEL` son los que usan esqueleto en GPU |
| `gente.js` | Gente de los pueblos: cabeza, manos y ropa con la malla anatómica real (`G.malla`), rasgos propios por personaje (`def`), y pelo, barba y telas como láminas continuas (`melena`, `barba`, `tela`, `cuello`), nunca tubos sueltos |
| `mat.js`, `geo.js` | Material común y constructor de geometría. Brillo -1/-2/-3 = lava/estrellas/oro |
| `fx.js`, `trail.js` | Partículas; `Ground` pinta grietas, sangre y avisos en una textura que lee el suelo |
| `audio.js` | Banco de sonidos, ambiente y música |
| `main.js`, `ui.js`, `menu.js`, `icons.js` | Bucle, controles, HUD, paneles y menú |
| `save.js` | Partida en `localStorage`; se guarda al subir de nivel, al terminar zona, al cambiar equipo, al salir y cada 15 s; se exporta e importa con un código en Ajustes |

`data/`: `m0`–`m13` materiales (`tools/mats.py`), `m14`–`m22` suelos (`tools/grounds.py`), `bodies.bin`, `anims.bin` (`tools/anim.py`), `sfx.mp3/json` (`tools/sfx.py`).

## Añadir cosas
- **Bioma:** entrada en `LOOK` (env.js) y en `BIOMES` (data.js), símbolo y color en `BC` (ui.js) y en la lista de `makeSonda` (items.js).
- **Enemigo:** `MOBS` (data.js), `MODEL` y, si es humanoide o gólem, `SKEL` (mobs.js); voz y sangre en render.js.
- **Zona o misión:** `ACT` / `QUESTS` en `story.js`; pieza de misión en `deco.js` y su efecto en `useObj` (sim.js).
- **Decorado de una zona:** `CIERRE` en `relieve.js`: `n` fondo y laterales, `s` lado de la cámara (piezas bajas), `b` segunda fila, `x` centros sobre los huecos, `m` cubierta del suelo. Míralas con `tools/piezas.py zona pieza,pieza salida.png`. Lo que tapa al héroe se vuelve translúcido solo (`U.hv` en `mat.js`). `v` son las escenas bajas dentro de las salas (campamento, esqueleto, círculo de cera): se pisan y no estorban; van a más de 6 m de lo que se puede usar.
- **Criterio de entorno (lo ha pedido Jan):** losas más pequeñas que el héroe, nada de hexágonos en el volcán y nada flotando sin explicación. El Osario es un recinto cerrado; solo jardín y firmamento dan al vacío, con islas de roca (`isla1`–`isla3`) y riscos colgantes bajo el borde.
- **Luz:** `so` en `LOOK` es la dirección del sol (lateral o a contraluz, nunca desde la cámara) y `lu` la fuerza de las luces locales. `Env.luces` hornea por zona una textura con el resplandor de lava, velas, setas y cristales (`EMI`) y la sombra de contacto (`PIE`): una pieza que brille se apunta en `EMI`, sin añadir luces de verdad. Las palmeras solo crecen en arena seca (`cay`).
- **Composición de escenario:** `SCENES` en `deco.js`. `path` en `LOOK` dibuja el sendero entre salas.
- **Efecto en el suelo:** `md: 1` con `y < .25` y ya sigue el relieve.

## Pruebas (clona en `/home/claude/bajamar`: las herramientas usan esa ruta)
Sin instalar nada: `node tools/prog0.mjs` (campaña con las 3 clases), `prog.mjs` (hasta el endgame), `balance.mjs`, `random.mjs`, `pace.mjs` (enemigos por zona), `loot.mjs` (botín), `conn.mjs` y `paso.mjs` (mapas conectados y con hueco para el héroe), `stuck.mjs` (zonas donde el bot se atasca; suele ser torpeza suya junto a esquinas), `nan.mjs`.
Con Playwright y Chromium, desde `tools/` (crea antes `tools/out`): `touch2.py` (recorrido táctil), `scroll.py` (desplazar paneles con el dedo, en horizontal y en vertical), `viaje.py` (pueblo, misión, portal, cambio de acto y conversión de una partida vieja), `bio.py cala,jardin` (biomas), `dec.py` (suelo y HUD a 660×360), `boss.py`, `perf.py`; `ct.py` junta las capturas en `/tmp/c.png`.
Los generadores de cuerpos, animaciones y sonidos necesitan las fuentes en `/home/claude/dl` (no incluidas, ver CREDITOS.md); solo hacen falta para regenerar esos datos.

Cuidados: el móvil de Jan muestra el juego a unos 660×360. El cuello de botella es la gráfica, no la lógica (menos de 1 ms). Evita más luces, más pasadas y animaciones CSS con `filter`.

## Despliegue
Vercel publica `site/` con cada cambio en `main` y antes ejecuta `tools/pwa.mjs`, que apunta en `sw.js` la huella de cada archivo. Requisito de Jan: **jugar sin internet**; la red solo se usa para actualizar. El juego instalado se sirve siempre desde el dispositivo, baja en segundo plano solo lo que cambió y aplica la versión nueva al volver a abrirlo. No añadas recursos externos (CDN, fuentes web). Prueba: `tools/off.py`.

## Pendiente
1. **Lo que diga Jan de Diezmo** tras jugarlo: ritmo de la campaña por actos, dificultad, sonido y fluidez. El viento de tierra firme (`ambC.mp3`, `tools/viento.py`) es nuevo y nadie lo ha escuchado; la música y los golpes son los de antes.
2. **Actos 2 a 4:** faltan enemigos exclusivos y composiciones propias (`SCENES`).
3. **Dragones**, como una actividad más del endgame y no la principal (inspiración: Hypixel SkyBlock). Ojos de varios tipos que caen en contratos; altar en zona propia; los ojos que pones deciden qué dragón es más probable y, cuantos más, más duro y mejor botín; un set de armadura por dragón con aspecto coherente y bonus; armas y objetos útiles; escamas para fabricar la pieza que falte.
4. Más actividades de endgame y clases.
