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

## Rama de trabajo
Todo lo nuevo está en `diezmo`. **`main` no se toca ni se fusiona hasta que Jan diga que sí** (actualiza su juego instalado). A 24-12-2026 no lo ha dicho: a la pregunta «¿rehago el pelo de los héroes antes o lo paso ya?» contestó «Rehaz».

## Pendiente (24-12-2026, tras jugar Jan la campaña entera y un mapa del endgame)
Su resumen: «parece más una alpha de testing que un juego completo». Lo marcado como *pista* sale de mirar el código por encima, sin reproducirlo.

**Fallos**
1. **Catastro (mapa del endgame):** el sitio que tocas no es el que se selecciona. *Pista:* `a_ca` en `ui.js` usa las coordenadas de `pt` (`main.js`), que suma `offsetLeft/offsetTop` y no tiene en cuenta desplazamientos ni transformaciones CSS. Probar en horizontal, en vertical con la interfaz girada, y con el mapa movido y ampliado.
2. **Fallo visual en la Escalinata Rota** (acto 3), captura en `notas/escalinata-fallo-visual.jpg`. Jan lo sitúa «en la isla flotante» y no detalla más. En la captura se ven dos cosas: hojas azules y blancas de borde dentado en el suelo junto a la heroína (origen sin identificar) y una rendija clara entre la hierba y la roca de la isla de la izquierda (`isla` en `relieve.js`). Revisar ambas. Dice que hay algún fallo visual más: repasar todas las zonas.

**Jugabilidad**
3. **Dificultad: «demasiado demasiado fácil»; «en general todos los enemigos son muy débiles, el balance está bastante mal».** No pudo apreciar ningún jefe después del acto 1 porque morían enseguida. Los enemigos le servían de paso para moverse más rápido con Paso Hondo. **Aclaración de Jan: el problema no es Paso Hondo en sí; con otras habilidades le pasaba igual.** Es el balance general: no lo arregles recortando esa habilidad. **Su partida está en `notas/partida-jan-24-12.txt`** (se importa en Ajustes) y se mide con `node tools/partida.mjs`:
   - Verdugo nivel 24, campaña completa más un mapa en **28 minutos, 830 bajas y 0 muertes**.
   - Paso Hondo (con rayo, sangui, espuma y pacto) da unos 2060 de daño por segundo; Salto 610 y Cardumen 415. Con cualquiera de ellas sobra daño.
   - Al nivel de cada zona, un enemigo normal del acto 4 tiene unos 180 de vida: muere de un toque. Pega unos 30 frente a 474 de vida, antes de resistencias (57–72 %).
   - Vida de los jefes medida contra ese daño: El Alguacil 0,4 s, Reina Cangreja 1,3 s, Serafín 2,2 s, El Acreedor 5,4 s. Con Salto: 1,5, 4,5, 7,3 y 18 s; y eso que Jan lo lleva **solo para moverse cuando no hay enemigos cerca** (apoyos segundo, veloz y pacto), no como ataque. No lo tomes como referencia de una habilidad de daño bien montada: una de verdad mataría aún más rápido. Es orientativo: usa su equipo final, no el que llevaba en cada jefe, y el daño teórico de la ficha.
   - `prog0.mjs` solo comprueba que la campaña se puede terminar; no sirve para saber si es difícil. El bot no juega como él.
   - Qué tocar: curvas `mobHp`/`mobDmg` y `hp` de `BOSSES` (data.js), cuánto daño y vida dan en general el equipo, los apoyos y el árbol, fases de jefe que no se puedan saltar por daño. Fijar antes objetivos de duración (por ejemplo, jefes de 1 a 3 minutos) y comprobarlos con esta partida, con varias habilidades distintas y con las otras clases. No arreglarlo solo con más vida: los enemigos tienen que ser una amenaza.
4. **Botín:** sale muchísimo y muy fácil. Reducirlo y añadir **filtro de botín**, que pide expresamente. Ya hay un filtro básico por rareza (`opt.filt`, en `main.js`), que él tiene sin activar: seguramente no lo encontró. Hacerlo visible y bastante más completo. Su partida: 20 raros y 6 únicos entre lo equipado, la bolsa y el alijo, a nivel 24.
5. **Misiones:** en los 4 actos son iguales (encontrar 3 cosas y matar al jefe). Quiere más variedad (`QUESTS` y objetivos de `ACT` en `story.js`).

**Aspecto y sonido**
6. **Pelo, cejas y barba de los tres héroes** (`hero.js`): flequillo en zigzag y barba de tubos. **Aprobado por Jan.** Usar el sistema de `gente.js` (`melena`, `barba`, cejas pintadas, iris y pupila propios); mirar los héroes sin casco y en el menú.
7. **Efectos de las habilidades:** no se ven espectaculares, les falta trabajo. Sin volver a los avisos en el suelo ni a los aros.
8. **Sonidos:** «bastante mejorables».

**De antes, sin empezar**
9. Actos 2 a 4: faltan enemigos exclusivos y composiciones propias (`SCENES`).
10. **Dragones**, como una actividad más del endgame y no la principal (inspiración: Hypixel SkyBlock). Ojos de varios tipos que caen en contratos; altar en zona propia; los ojos que pones deciden qué dragón es más probable y, cuantos más, más duro y mejor botín; un set de armadura por dragón con aspecto coherente y bonus; armas y objetos útiles; escamas para fabricar la pieza que falte.
11. Más actividades de endgame y clases; paneles de inventario y habilidades sin rediseñar.

Orden propuesto (Jan no lo ha confirmado): 1 y 2, luego 3 y 4 juntos, 5, 6, 7 y 8.
