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
- **Campaña (la 1.0 será de 6 actos × 6 zonas, ver `notas/plan-1.0.md`; hoy):** el acto I ya tiene 6 zonas y los otros tres siguen con 3; cada acto con pueblo, secundarias y jefe. Se camina de zona a zona; hito de viaje en cada una y portal al pueblo. Los enemigos vuelven al entrar de nuevo desde el pueblo, no al usar el portal.
  - I Horca Vieja: páramo `a1`, portazgo `n1`, barbechos `a2`, aldea `n2`, cerería `n3`, camposanto `a3` (El Alguacil). II Puerto Tregua: playa, quillas, salina (Reina Cangreja). III El Claustro: escalinata, osario, jardín alto (Serafín). IV La Fragua Fría: hornos, bóvedas, firmamento (El Acreedor).
- **Misiones secundarias:** recompensa fija, permanente y visible antes de hacerlas (`QUESTS` en `story.js`).
- **Misiones por fases (`mision.js`, 24-12-2026):** cada misión es una lista `f` de fases; `MAIN` (story.js) tiene la principal de cada zona, que es la que abre la salida, y `QUESTS` con `f` las secundarias. Tipos en `FASE`: `usar` (con `dur`, quedarse al lado; `trampa`), `matar` (`campana` levanta a los caídos, `hasta` huye), `guarda`, `buscar`, `cruzar`, `escoltar`, `aguantar` (con `luz` o `aliado`), `elegir`, `romper`, `velas`, `testigos`, `varios` (a la vez) y `jefe`. Las secundarias de los actos II a IV siguen con el sistema viejo (`use`/`kill`) hasta que se rehagan.
  - **Solo se falla muriendo:** la misión empezada vuelve a su primera fase. Una fase `fija` (el jefe) no se pierde: contra el Alguacil solo se repite el Alguacil. Las personas no mueren, caen y se levantan quedándote a su lado.
  - Personas en `w.gente`, rejas en `w.puertas` (se comprueban por el lado del que vienes), oscuridad en `w.luz` (`noche` en render.js, sin luces nuevas). `m.guia()` es el texto en pantalla y `m.meta()` adónde ir (lo usa el bot).
  - Partidas viejas: con el jefe de un acto hecho, el acto cuenta como cerrado aunque falten zonas nuevas; esas quedan abiertas en Caminos (`abrir`).
- **Campaña pausada:** pocos enemigos, duros y con reacciones. De ~40 por zona al principio a ~65 al final (`num` en `ACT`).
- **Endgame denso** y ampliable a propósito: cláusulas, fincas vecinas, privilegios permanentes (`STARS`) y Recargo suben la cantidad.
- **Botín escaso** (`rf`, `e0` en `sim.js drops`): unos 12 objetos por zona en campaña. El filtro (`filtro.js`, `h.fil`, uno por personaje) decide qué se ve y se recoge; se abre desde la Bolsa y desde Ajustes.
- **Dificultad (medida con `tools/dificultad.mjs`, reglas iguales para todas las habilidades):**
  - *Objetivos:* enemigo normal 1–5 s, élite rara 5–40 s, jefes de 1 a 3 minutos con una build normal y nunca menos de unos 25 s con la mejor. Golpe de jefe 15–25 % de la vida; de enemigo normal, 8–20 %.
  - *Entereza* (`entereza`): un único golpe no quita de una vez más del 42 % (28 % azules, 14 % raras; en contratos 60/40/20); lo que pase cuenta un 20 %.
  - *Aguante de jefe* (`aguante`, rehecho el 25-12-2026): hasta un 1,1 % de vida por segundo entra todo y desde ahí el daño cuenta en logaritmo (diez veces más daño, casi el doble de rápido). Así los tiempos se parecen entre habilidades y **entre jefes (lo pidió Jan)**. Se mide con `tools/jefes.mjs` (tabla de jefes × habilidades sin parar de pegar, el mínimo posible): campaña, medianas de 53–67 s y nada por debajo de 36 s; `CATASTRO=1`, 62–84 s y el Leviatán, 94–134 s. Jugando (`dificultad.mjs`), casi todo entre 75 y 135 s. En contratos y Catastro la vida del jefe baja un 7 % por rango (`boss` en sim.js) porque la fórmula general crecía más que el héroe. Con `m` .0085 el Verdugo moría el doble: cuerpo a cuerpo no se pega todo el rato. Si tocas a un jefe, pasa la tabla entera.
  - *Fases* (`tope`): a 2/3 y a 1/3 de vida el daño sobrante se pierde, 2,2 s invulnerable (la barra se vuelve de hierro), refuerzos y más ritmo; en la tercera encadena ataques. No se saltan por daño.
  - *Interrupciones* (`stagger`): un golpe solo corta el ataque enemigo al principio y luego hay 1,7 s en los que no. Los jefes no se vuelven a aturdir hasta pasados 16 s.
  - Los ataques que salen a la vez (cruz de rayos, ráfagas) llevan `gr` y solo hieren una vez.
  - *Escopeta* (números de Jan, 25-12-2026; `ESCO` en stats.js, `salva`/`escopeta`/`orbes`/`revienta` en sim.js): de un mismo lanzamiento, cada proyectil que se suma **en el mismo enemigo** hace el 60 % del anterior, mínimo un 10 % del primero (100, 60, 36, 22, 13, 10…). La cuenta es de cada enemigo: dar a varios distintos no resta. Solo la tienen las habilidades con la **etiqueta `escopeta`** (idea de Jan): Jabalina, Abanico, Bola de Brasas, Orbe, Espantajo, Sentencia y Pararrayos. Una habilidad de proyectil nueva: decide si lleva la etiqueta. A la vuelta (nodo del árbol) empieza otra vez. Se comprueba con `tools/escopeta.mjs`. El primer proyectil del Abanico pega más (`eff` 1.15) para compensar: 2–6 s por enemigo normal en el bot.
  - *Andanada, sin escopeta (Jan, 25-12-2026):* cada jabalina hace todo su daño, pero solo a quien pilla donde se clava (`pr` .6 m). 11 jabalinas, más juntas hacia el centro; la gracia es que varias caigan en el mismo sitio. Apunta a donde está el enemigo al caer, no al empezar el gesto. Se ve con `jabalina`/`lluvia` en ataques.js (`tools/lluvia.py`).
  - *Sentencia* (Montera, 25-12-2026; la Lightning Fury de Diablo 2 con aire de paladín, `k: 'sent'`, `parte` en sim.js): la jabalina siempre es una; al clavarse sale una lanza de luz hacia cada enemigo cercano. **Por petición de Jan, cantidad de proyectiles, perforación, encadenar y retorno se aplican solo a esas lanzas**; al volver, vuelven a donde se clavó. Floja contra un solo enemigo a propósito.
  - *Pararrayos* (Bruja, 25-12-2026; la Lightning Spear de Diablo 4, `k: 'caza'`, `cazar` en sim.js): relámpago vivo que caza solo 6 s, hasta 3 a la vez. Jan no quiso la flecha de hierro del principio: el cuerpo es una descarga (`ha_chispa`) que cambia de forma 20 veces por segundo, con estela, arcos al suelo y un rayo del cielo en cada golpe. Ataca sin que arriesgues nada, así que su daño por golpe va bajo (con `eff` .8 el bot acababa la campaña en 35 minutos sin morir).
  - Los apoyos y nodos de «más daño» se multiplican entre sí: si añades uno, no pases del 20–25 %.
- Únicos que cambian cómo se juega (23; `UNIQ` en data.js, con peso `w` y `boss` si solo los suelta un jefe). Armaduras con variantes visibles. **Los del Serafín (25-12-2026, aprobados por Jan):** *Filo del Guardián* (`plumas`, `empluma`: cinco plumas clavadas estallan; la cura cuenta una vez cada 0,8 s), *Aureola Rota* (`halo`, para un golpe de más del 3 % de la vida y vuelve a los 10 s) y *Alas Cosidas* (`vuelo`; Jan las quiso de **amuleto y cerrando un hueco de anillo**: `cosido` en stats.js, el anillo va a la bolsa). Lo que se mueve aparte del cuerpo (aureola en cinco trozos y alas) está en `galas`/`posaGalas` de hero.js. Se comprueban con `tools/unicos.mjs` y se miran con `tools/unicos.py salida.jpg clase arma tela hueco:único`. La build tipo Flicker Strike es «Paso Hondo» y necesita varias piezas.
- **Paso Hondo (diseño de Jan, 24-12-2026, al estilo de Infernal Step de PoE2): mucha movilidad, pero no evita golpes.** Sin invulnerabilidad ni enfriamiento. Cada uso es una ráfaga automática (`flick`): 5 saltos, +1 por cada 4 de Deuda, +2 con el Colmillo. Al acabar hay una pausa quieto y expuesto (`pausa`, evento `flickEnd`) que el botón va rellenando y que solo corta la esquiva; sin enemigos a tiro no hay pausa. La velocidad de acción acelera saltos y pausa por igual. **El Ímpetu ya no salta enfriamientos:** se gasta entero al empezar y da 8 % más de daño a la ráfaga por carga (daño y no velocidad, porque la velocidad acortaría la pausa). Se dirige con el joystick o arrastrando el botón (`hacia`): con dirección atraviesa al enemigo, sin ella se queda en su lado; si no hay nadie hacia donde apunta el joystick, salta al más cercano. Zancada libre de 5,5 m, sin Deuda ni pausa y con 1,5 s de enfriamiento propio, si no hay enemigos a tiro o si arrastras el botón hacia un hueco. La herida de la Deuda se cobra por salto (`dk`) y está calibrada para costar por minuto parecido a antes: Jan la ve bien, no la toques sin que lo pida. Colmillo del Prestamista (números de Jan): 2 saltos más y pausa un 20 % más corta, a cambio de un 10 % menos de daño y un 15 % de la vida actual por ráfaga, al acabarla (no puede matar). Números en `S('paso')` (data.js); se comprueba con `tools/deuda.mjs`, `golpes.mjs` y `pasohondo.py`.
- **Sin avisos en el suelo ni aros (lo pidió Jan, rompen la inmersión):** nada de círculos, conos o líneas para los ataques enemigos, ni aros en élites, misiones o héroe. El ataque se lee en el cuerpo: preparación rápida, pausa y golpe seco (`seq` en mobs.js) y un destello del arma. Lo que golpea lejos del enemigo tiene una causa visible (`presagio` en render.js: algo que cae con su sombra, tierra que se mueve, estática, escarcha). Las élites se reconocen por lo que le pasa a su cuerpo (`senas`). Un ataque nuevo necesita su señal en el mundo, no un dibujo.
- **Ataques enemigos (25-12-2026, `ataques.js`):** cada uno responde con su propia materia y con volumen, no con destellos: el gólem levanta losas, el Escribano clava una pluma con tinta y hielo, el Labriego lanza su horca, el Alguacil tira grilletes y engancha con una cadena, la Reina saca sal, el Serafín brasa y El Acreedor monedas y hielo. El filo sigue el recorrido real de la mano (`arcoMob` en mobs.js). Un enemigo nuevo apunta sus piezas en `USA` para que se construyan al entrar en la zona. No uses `t` como dato de un evento: `emit` lo reserva para el nombre (ese choque dejó mudos y sin dibujo todos los impactos a distancia hasta esta fecha).
- **El Acreedor (`MODEL.rape`):** cobrador alto con esqueleto, balanza por yugo (monedas a un lado, un alma ardiendo al otro), tres coronas apiladas de los reyes que pagaron, máscara de oro partida y manto de contratos. Los gestos de cada patrón están en `SKEL.rape.casts`.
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
| `mision.js` | Motor de misiones por fases y sus tipos (`FASE`) |
| `stats.js`, `items.js` | Cálculo de estadísticas; generación y crafteo de objetos |
| `filtro.js` | Filtro de botín: qué pasa, preajustes y grupos de modificadores |
| `world.js` | Terreno por salas con campo de distancias; garantiza que todo esté conectado |
| `render.js` | Escena, cámara, eventos a efectos y sonido, calidad automática |
| `env.js` | Aspecto de cada bioma (`LOOK`), decorados (`DECO`), suelo, agua, lava, vacío |
| `deco.js` | Decorados de tierra firme, piezas de misión (`q_x` y su versión usada `q_x_`), pueblos (`TOWNS`) y composiciones por sala (`SCENES`) |
| `deco3.js` | Zonas nuevas del acto I y piezas de sus misiones. Usa `g.caja` para tablas y sillares: `slab` pierde lados con el detalle reducido |
| `relieve.js` | Lo que cierra cada zona (riscos, verjas, trigo, cascos…), piezas de centro, cubierta del suelo y su reparto (`CIERRE`) |
| `hero.js`, `anim.js`, `body.js` | Héroe, armaduras y armas; animación por clips |
| `mobs.js`, `mobs2.js` | Modelos de enemigos, jefes y personajes (los de Diezmo, en `mobs2.js`); `SKEL` son los que usan esqueleto en GPU |
| `gente.js` | Gente de los pueblos: cabeza, manos y ropa con la malla anatómica real (`G.malla`), rasgos propios por personaje (`def`), y pelo, barba y telas como láminas continuas (`melena`, `barba`, `tela`, `cuello`), nunca tubos sueltos |
| `piezas.js` | Carga `piezas.bin` y las estampa en el constructor: `pieza`, `encaja` (en una caja), `bloques` (muro por hiladas), `madero`/`tabla`, `tonel`, `vela`, `sello`, `follaje`, `mechon`, `palma` |
| `deco4.js` | Decorados rehechos con piezas esculpidas; **manda sobre los del mismo nombre** en env, deco, deco3 y relieve |
| `arenas.js`, `deco5.js` | Arenas de los jefes: qué lleva cada una y con qué se choca (datos, también los usa `world.js`); y sus piezas (`ar_…`) |
| `mobs3.js` | Enemigos rehechos con piezas esculpidas; **manda sobre los del mismo nombre** en mobs y mobs2 (cangrejos, gólems, coloso, ánima, zarza, polilla, prisma y el Errante; alas y cabeza del Serafín) |
| `mar.js` | Oleaje de la playa, compartido por agua, arena y piedra (`OLA`): `ola` da la fase de la ola, `alza` el vaivén y `sube` lo que trepa por la arena. `Mar` corta cada roca a ras de agua y hornea un mapa (r distancia a la roca, g cuánto da al mar abierto, b franja que barre la ola, a si llega el mar); también lanza las salpicaduras |
| `mat.js`, `geo.js` | Material común y constructor de geometría. Brillo -1/-2/-3 = lava/estrellas/oro |
| `ataques.js` | Todo lo visual de los ataques enemigos: piezas 3D (`PROPS.fx_*`), lo que brota del suelo (`brota`), impactos (`golpe`), golpe y disparo de los normales (`pega`, `dispara`, `clava`), proyectiles (`vuela`), lo que cae (`caida`), cadena, embestida y onda |
| `fx.js`, `trail.js` | Partículas; `Ground` pinta grietas, sangre y avisos en una textura que lee el suelo |
| `audio.js` | Banco de sonidos, ambiente y música |
| `main.js`, `ui.js`, `menu.js`, `icons.js` | Bucle, controles, HUD, paneles y menú |
| `save.js` | Partida en `localStorage`; se guarda al subir de nivel, al terminar zona, al cambiar equipo, al salir y cada 15 s; se exporta e importa con un código en Ajustes |

`data/`: `m0`–`m13` materiales (`tools/mats.py`), `m14`–`m22` suelos (`tools/grounds.py`), `m23`–`m33` piedra, madera, tejas y hojas del entorno (`tools/escultor/texturas.py`), `piezas.bin` (`tools/escultor`), `bodies.bin`, `anims.bin` (`tools/anim.py`), `sfx.mp3/json` (`tools/sfx.py`).

## Añadir cosas
- **Bioma:** entrada en `LOOK` (env.js) y en `BIOMES` (data.js), símbolo y color en `BC` (ui.js) y en la lista de `makeSonda` (items.js).
- **Enemigo:** `MOBS` (data.js), `MODEL` y, si es humanoide o gólem, `SKEL` (mobs.js); voz y sangre en render.js.
- **Zona o misión:** `ACT` / `QUESTS` en `story.js`; pieza de misión en `deco.js` y su efecto en `useObj` (sim.js).
- **Decorado de una zona:** `CIERRE` en `relieve.js`: `n` fondo y laterales, `s` lado de la cámara (piezas bajas), `b` segunda fila, `x` centros sobre los huecos, `m` cubierta del suelo. Míralas con `tools/piezas.py zona pieza,pieza salida.png`. Lo que tapa al héroe se vuelve translúcido solo (`U.hv` en `mat.js`). `v` son las escenas bajas dentro de las salas (campamento, esqueleto, círculo de cera): se pisan y no estorban; van a más de 6 m de lo que se puede usar.
- **Sin formas primitivas (Jan, 25-12-2026: «parecen de Roblox»):** nada de cajas, bolas, conos ni cilindros a la vista en el entorno. El suelo y sus texturas le gustan: no se tocan. Con `g.deco` puesto (lo pone `decoGeo`), `slab`/`caja` de piedra o madera, los palos rectos, los charcos, los sacos y los lacres se cambian solos por piezas esculpidas (`labra` y `bulto` en geo.js), así que las funciones viejas siguen valiendo.
- **Taller de escultura (`tools/escultor/`):** cada pieza es una lista de pasos sobre un volumen (masa → formas → roturas → desgaste), luego se simplifica y se hornean sombra y color. `python3 esculpe.py ver tumbas l_arco /tmp/v.jpg` saca una lámina con cada paso: **míralos antes de hornear** (lo pidió Jan: paso a paso, no de golpe). `python3 esculpe.py hornea [familia] [pieza]` rehace `site/data/piezas.bin` (sin caché en `/tmp/escultor` hay que hornear todas las familias, unos 5 minutos). Lo que se tiñe con la piedra del bioma lleva `tinte` y usa `PIEDRA`. Necesita `pip install trimesh scikit-image fast-simplification embreex numba cairocffi`. Las capas `m23`–`m33` salen de `texturas.py` (27 y 33 son hojas recortadas: la opacidad va en el cuarto cuadrante).
- **Ver y medir decorados:** `tools/galeria.py bioma pieza,pieza salida.jpg [columnas]` (luz neutra, con triángulos), `gasto.py zona` (qué pieza gasta más) y `carga.py` (total; referencia: entre 300 y 800 mil triángulos con sombra, no subir de ahí). Las piezas pequeñas repetidas (`s_…`) no pasan de unos 90 triángulos.
- **Criterio de entorno (lo ha pedido Jan):** losas más pequeñas que el héroe, nada de hexágonos en el volcán y nada flotando sin explicación. El Osario es un recinto cerrado; solo jardín y firmamento dan al vacío, con islas de roca (`isla1`–`isla3`) y riscos colgantes bajo el borde.
- **Luz:** `so` en `LOOK` es la dirección del sol (lateral o a contraluz, nunca desde la cámara) y `lu` la fuerza de las luces locales. `Env.luces` hornea por zona una textura con el resplandor de lava, velas, setas y cristales (`EMI`) y la sombra de contacto (`PIE`): una pieza que brille se apunta en `EMI`, sin añadir luces de verdad. Las palmeras solo crecen en arena seca (`cay`).
- **Qué decorado se dibuja** (`Env.cull`): lo decide la cámara, más lo cercano que da sombra. No vuelvas a una caja fija alrededor del héroe: las islas y agujas del fondo aparecían y desaparecían en pantalla. Se comprueba con `tools/fondo.py jardin,cosmos` (debe dar 0 o casi; algún resto suelto es del teletransporte de la prueba). Lo que flota por debajo del suelo se difumina hacia el color del cielo (`U.ci`), no hacia la niebla de la zona.
- **Arenas de jefe (`arenas.js`):** cada bioma con jefe de campaña tiene su lista de piezas con coordenadas desde el centro de la sala (-z es el fondo). `c` es el choque (círculo o tramo), `b: 1` lo hace bajo (los disparos pasan por encima), `f: 1` marca la pieza principal, que se adelanta si la entrada llega por detrás; las demás se quitan si estorban el paso. El centro (3 m) queda siempre libre para el portal. Entre obstáculos deja 4 m o más: la Reina mide 1,6 de radio. Se comprueban con `tools/arenas.mjs` (paso y centro), `acoso.mjs` (que el jefe te alcance) y `arenas.py salida` (capturas).
- **Enemigo esculpido:** formas en `tools/escultor/fauna.py`, `golems.py` y `espectros.py`; se montan en `mobs3.js` con `g.pieza`. `pinta` repinta por altura, normal o ruido (sal, barro, lava en las juntas). Las hojas recortadas no se ven en enemigos: usa `hoja`. Se miran con `tools/bestiario.py enemigo,enemigo salida.jpg [columnas] [giro] [altura] [zoom] [ataque]`.
- **Habilidad nueva:** `S(...)` en data.js, su `k` en `fire` (sim.js), `KIND` (anim.js) y la estimación de `dps` (stats.js), orden en `LEARN` (story.js) e icono: `IO` y `P` en icons.js, `K`/`P` en `tools/icons.html`, `icr.html` e `icons.py`, y el ancho de `.ico` en style.css (100 % × iconos). `python3 icons.py nuevos` añade los últimos al atlas sin repintar los demás. Lo que lanza el héroe se esculpe en `tools/escultor/armas.py` y se dibuja en `lanza`, `sentencia`, `alas` y `rayo` de ataques.js. Se mira con `tools/habil.py salida.jpg clase arma tela habilidad,apoyo zona fotogramas zoom`.
- **Manos (Jan, 25-12-2026): nunca una bola con palos por dedos.** Se modelan enteras: palma, nudillos, falanges articuladas y pulgar. Hay tres en `tools/escultor/manos.py`: `mano` (relajada), `garra` y `agarre` (puño cerrado sobre un mango a lo largo de z). En `human` se eligen con `man: s => …` y las estampa `mano()` de `mobs3.js`. Quien lleva algo en la mano **tiene que estar agarrándolo**: míralo de cerca con el sexto dato de `bestiario.py` (hueso 8 derecha, 5 izquierda). Vale igual para héroes, personas y estatuas.
- **Faldas y túnicas:** `toga` cuelga de la cadera y `falda` (mat.js) la aparta por fuera de las piernas, con nueve puntos por fotograma guardados tras los huesos (`BW` en mobs.js). Con `falda: 1` los muslos se recogen mientras está de pie, para que no asomen al correr. Gestos sueltos: `bestiario.py serafin:spr:0.5`.
- **Composición de escenario:** `SCENES` en `deco.js`. `path` en `LOOK` dibuja el sendero entre salas.
- **Efecto en el suelo:** `md: 1` con `y < .25` y ya sigue el relieve.

## Pruebas (clona en `/home/claude/bajamar`: las herramientas usan esa ruta)
Sin instalar nada: `node tools/prog0.mjs` (campaña con las 3 clases), `prog.mjs` (hasta el endgame), `balance.mjs`, `random.mjs`, `pace.mjs` (enemigos por zona), `loot.mjs` (botín), `dificultad.mjs` (**la que vale para balance**: las tres clases con 12 builds, o `jan` para su partida rebobinada a cada nivel; `N=5` repeticiones; el bot no esquiva proyectiles, así que exagera las muertes en El Acreedor), `conn.mjs` y `paso.mjs` (mapas conectados y con hueco para el héroe), `stuck.mjs` (zonas donde el bot se atasca; suele ser torpeza suya junto a esquinas), `nan.mjs`. De misiones: `misiones.mjs [zona] [N]` (en qué fase se queda el bot, cuánto dura y muertes) y `nombres.mjs` (nada se queda sin nombre: en `S(...)` de data.js una propiedad `n` pisa el nombre, las cantidades van en `num`), `pegado.mjs clase habilidad,apoyo zona nivel` (duración del jefe según la distancia de disparo), `nanvida.mjs` (personaje recién creado contra lo primero que sale: la vida no puede dar NaN), `morir.mjs` (muere en cada fase y comprueba que vuelve limpia).
Con Playwright y Chromium, desde `tools/` (crea antes `tools/out`): `touch2.py` (recorrido táctil), `scroll.py` (desplazar paneles con el dedo, en horizontal y en vertical), `misiones.py n1,n2` (captura de cada misión en su momento clave, en `/tmp/c.png`), `carga.py` (triángulos y llamadas por zona), `viaje.py` (pueblo, misión, portal, cambio de acto y conversión de una partida vieja), `bio.py cala,jardin` (biomas), `dec.py` (suelo y HUD a 660×360), `boss.py`, `perf.py`, `catastro.py` (toca cada finca y comprueba cuál se selecciona), `repaso.py a7,a9 8` (varias vistas por zona), `punto.py` (una de esas vistas ampliada), `bandada.py`, `filtro.py` (filtro y cambio de fase con la partida de Jan), `pasohondo.py`, `ataques.py salida.jpg "ahogado@paramo,rape:cross!@cosmos"` (tira de fotogramas de un ataque; `!` es segunda fase), `retrato.html?k=rape` con `shot.py` (enemigo con esqueleto de cerca), `vibora.py` (animación de la víbora fotograma a fotograma); `ct.py` junta las capturas en `/tmp/c.png`.
Los generadores de cuerpos, animaciones y sonidos necesitan las fuentes en `/home/claude/dl` (no incluidas, ver CREDITOS.md); solo hacen falta para regenerar esos datos.

Cuidados: el móvil de Jan muestra el juego a unos 660×360. El cuello de botella es la gráfica, no la lógica (menos de 1 ms). Evita más luces, más pasadas y animaciones CSS con `filter`.

## Despliegue
Vercel publica `site/` con cada cambio en `main` y antes ejecuta `tools/pwa.mjs`, que apunta en `sw.js` la huella de cada archivo. Requisito de Jan: **jugar sin internet**; la red solo se usa para actualizar. El juego instalado se sirve siempre desde el dispositivo, baja en segundo plano solo lo que cambió y aplica la versión nueva al volver a abrirlo. No añadas recursos externos (CDN, fuentes web). Prueba: `tools/off.py`.

## Rama de trabajo
Diezmo está en `main` desde el 24-12-2026: Jan pidió la fusión. Cada cambio en `main` actualiza su juego instalado, así que **el trabajo nuevo va en la rama `diezmo` y solo se fusiona cuando él lo diga**.

## Pendiente (24-12-2026, tras jugar Jan la campaña entera y un mapa del endgame)
Su resumen: «parece más una alpha de testing que un juego completo». 

**Hecho en la rama `diezmo` (24-12-2026, sesión de tarde), a falta de que Jan lo juegue:**
1. **Catastro:** el `<svg>` no tiene `offsetLeft`, así que no se restaba la barra lateral. `pt` usa ahora el rectángulo real.
2. **Escalinata:** las «hojas azules» eran los cuervos de Bandada (rehechos en `mobs2.js`, `PROPS.fish`); la rendija salía de que la tapa de la isla perdía lados con el detalle reducido. En el repaso también se arregló: roca con la textura estirada en los bordes, borrones blancos y aros en el suelo del Firmamento, setas octogonales y cimas planas de los riscos.
3. **Dificultad:** ver «Dificultad» en Decisiones de diseño. Con la partida de Jan los jefes pasan de 1–23 s a 24–154 s según habilidad. **Por vigilar:** Paso Hondo ya recibe golpes, pero mata a los jefes en 28–38 s con el equipo de Jan. El Verdugo medio sufre en los jefes; se le dio más vida, armadura y 6 % menos de daño recibido.
4. **Botín:** cerca de un 40 % menos y filtro completo.
- **Víbora de Surco** (`morena`): animación propia en `mat.js` (piezas 15 y 16). La onda va con la distancia recorrida: nunca multipliques `uT` por una velocidad que cambia, da latigazos.

**Jugabilidad**
- **Aguante de los jefes: hecho en `diezmo` (25-12-2026), a falta de que Jan lo juegue.** El Alguacil duraba 14–25 s con la Montera pegada; ahora unos 48 s como mínimo con Abanico. **Por vigilar:** el Verdugo, que sigue siendo quien más muere en los jefes.
5. **Campaña 1.0 y misiones: en marcha.** Motor de fases y acto I completo hechos en `diezmo` (24-12-2026, noche). Jan lo jugó entero el 25-12-2026: «bastante mejor que antes», salvo el jefe (arriba). Falta que diga qué piensa de las misiones antes de seguir con el acto II. **Lee `notas/plan-1.0.md`**: separa lo que Jan ha decidido de lo que falta que apruebe.

- **Acto VI:** Jan quiere un final demencial con un jefe enorme y arena propia; El Acreedor se queda en el IV. Está en `notas/plan-1.0.md`; primero propuestas.

**Aspecto y sonido**
6. **Pelo, cejas y barba de los tres héroes** (`hero.js`): flequillo en zigzag y barba de tubos. **Aprobado por Jan.** Usar el sistema de `gente.js` (`melena`, `barba`, cejas pintadas, iris y pupila propios); mirar los héroes sin casco y en el menú.
7. **Efectos:** los de los ataques enemigos, **hechos en `diezmo` (25-12-2026), a falta de que Jan los juegue**. Sentencia, Pararrayos y Andanada ya los tienen; faltan los de las demás habilidades del héroe; las piezas de `ataques.js` (`brota`, `hiela`, `arde`, `rompe`) sirven de base.
8. **Sonidos:** «bastante mejorables».
- **El Acreedor:** modelo rehecho entero (25-12-2026), a falta de la opinión de Jan.

- **Arenas y enemigos (25-12-2026):** las cuatro arenas, la Reina Cangreja y los enemigos de `mobs3.js`, hechos en `diezmo` a falta de que Jan los juegue. Siguen con modelo antiguo: Colgado, Encerado, Calcinado, Rezador de Ascuas, Labriego, Escribano, Centinela y Lancera (cuerpos correctos, ropa y cabezas mejorables), El Alguacil (sombrero) y Leviatán.
- **Mar y rocas:** hecho en `diezmo` (25-12-2026), a falta de que Jan lo juegue. En calidad baja (`mino` 0) se apaga la espuma de las rocas. Se mira con `tools/mar_ver.py salida.jpg 3 .7 1.7` (zoom negativo: rocas de la arena).
- **Entorno:** todos los decorados de los 4 actos rehechos en `diezmo` (25-12-2026), a falta de que Jan lo vea en el móvil. **Por vigilar:** la fluidez en su Oppo con las hojas recortadas y las texturas nuevas (unos 15 MB más de memoria de vídeo).

**De antes, sin empezar**
9. Actos 2 a 4: faltan enemigos exclusivos y composiciones propias (`SCENES`).
10. **Dragones**, como una actividad más del endgame y no la principal (inspiración: Hypixel SkyBlock). Ojos de varios tipos que caen en contratos; altar en zona propia; los ojos que pones deciden qué dragón es más probable y, cuantos más, más duro y mejor botín; un set de armadura por dragón con aspecto coherente y bonus; armas y objetos útiles; escamas para fabricar la pieza que falte.
11. **Jefes como objetivo final del Catastro (decidido por Jan, 25-12-2026):** cada catastro del endgame se completa venciendo a un jefe final. Falta concretar cuáles, cómo se llega a ellos y qué dan.
12. **Por hablar con Jan más adelante (25-12-2026; no construir nada sin esa conversación):**
    - más clases;
    - jefes del endgame que no salgan en la campaña;
    - mecánicas para que el jugador personalice el contenido de sus catastros.
13. Más actividades de endgame; paneles de inventario y habilidades sin rediseñar.

Orden (confirmado por Jan): sigue 5, luego 6, 7 y 8. Antes, preguntar qué tal la dificultad.
