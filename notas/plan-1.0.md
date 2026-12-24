# Plan de la campaña 1.0 (24-12-2026)

**Decidido** es lo que ha dicho Jan. **Propuesta** es de Claude y falta que Jan la apruebe: no la des por cerrada.

## Decidido por Jan
- Versión 1.0: **6 o 7 actos** y unas **2 horas de campaña** en total con una build promedio.
- **Todos los actos se alargan a más zonas.**
- **Más misiones principales, y que obliguen a hacer cosas diferentes** (no solo llegar al final o matar al jefe).
- Le gustan las secundarias de la tabla de abajo, **menos la de los Hornos, que le parece floja**.
- **Fallar una misión = morir.** La misión tiene que ser peligrosa para el jugador; si muere, la empieza de nuevo. No hay fallos por otra causa ni se pierde para siempre.
- **A partir del acto 4 las misiones son más elaboradas**: el jugador ya es más veloz e ir del punto A al B deja de costarle. La dificultad tiene que venir de lo que se hace, no de la distancia.

## Secundarias aprobadas (mismas recompensas de `QUESTS`)
| Acto | Primera | Segunda |
|---|---|---|
| I | **Colgados:** al bajarlos, uno se levanta contra ti | **Granero:** le prendes fuego y aguantas lo que sale |
| II | **Marineros:** los escoltas hasta la salida | **Partebarcas:** sigues su rastro; huye herido dos veces |
| III | **Centinelas:** despiertan y luchan a tu lado | **Árbol negro:** se defiende con raíces mientras lo talas |
| IV | Hornos: **por rehacer** | **Deudores:** uno de los presos es un Recaudador disfrazado; hay que darle más fases por ser del acto 4 |

Como solo se falla muriendo, los marineros no mueren: caen y hay que levantarlos bajo ataque.

## Propuestas pendientes de que Jan las apruebe
- **6 actos × 4 zonas = 24 zonas, a unos 5 minutos cada una.** Mejor 6 con más detalle que 7. Hoy son 12 zonas y el bot tarda 40–53 min con builds medias (`dificultad.mjs`); Jan puede tardar otra cosa: preguntarle cuánto le duró.
- **Reparto:** I, II y III ganan una zona. IV La Fragua Fría se queda con Hornos y Bóvedas, dos zonas nuevas y jefe propio. V, acto nuevo: la capital, a la que embargaron la voz; allí sigue el rey que firmó. VI, el Firmamento y El Acreedor pasan aquí como final, con zonas nuevas. Nombres provisionales.
- **Principales por acto,** cada una con una mecánica que no se repite. Ejemplo del I: el Alguacil no aparece hasta romper sus tres sellos, cada uno defendido de una forma.
- **Hornos, versión nueva, en tres fases:**
  1. *Cegar las bocas:* cada una se apaga de un modo (volcar un crisol, cortar el fuelle que mueven los condenados, atraer la embestida de un gólem contra ella). Cada boca que cae sube la colada y cambia por dónde se puede pasar.
  2. *La colada se desborda:* la salida queda cortada y hay que cruzar mientras el suelo se cierra, con enemigos que salen del metal.
  3. *Lo que se fundía se levanta:* un coloso hecho de puertas y campanas. Su coraza solo se abre cuando le cae encima la colada que tú sueltas.
- **Regla para los actos 4 en adelante:** al menos dos fases con objetivos distintos, algo que cambie el terreno o el combate a mitad y un remate que no sea «mata a todos».
- **Sin decidir:** misiones con elección (perdonar o cobrar) que cambien la recompensa. Jan no ha contestado.

## Cuidados técnicos
- `QUESTS` solo sabe `use` y `kill`. Antes de escribir misiones hace falta un motor de fases en `sim.js` (usar, matar, aguantar, escoltar, perseguir, cruzar) que sirva para principales y secundarias, y aliados que peleen.
- Al morir se reinicia **la misión en curso desde su primera fase**; lo ya cobrado no se pierde.
- **Partidas viejas:** no reutilices ni renombres `a1`–`a12`; las zonas nuevas llevan identificador nuevo y el orden lo da `ACT`. `ended` (story.js) mira `a12`: quien ya lo tiene hecho conserva el endgame abierto y no puede quedarse encerrado en un acto nuevo. Pruébalo con `notas/partida-jan-24-12.txt` y `viaje.py`.
- Hay que repartir de nuevo niveles de zona, experiencia, `LEARN`/`gemAt`, puntos (`rew`) y juramentos (`asc`) para 24 zonas, y volver a medir con `dificultad.mjs`, `pace.mjs` y `loot.mjs`. Sus listas de zonas están escritas a mano.
- Sin avisos en el suelo ni aros: el objetivo se entiende por el mundo (rastro, humo, sonido, gente que se mueve).
- Cada zona nueva necesita su aspecto (`LOOK`, `CIERRE`, `SCENES`), no un bioma repetido, y capturas antes de entregarla.

## Orden propuesto
1. Preguntar a Jan: qué tal la dificultad y Paso Hondo, cuánto le duró la campaña, y si aprueba las propuestas.
2. Motor de fases y acto I completo (4 zonas, principales y secundarias). Que lo juegue antes de seguir.
3. Actos II a VI, de uno en uno.
