# Odyssey DS — auditoría de movimientos Mario (V2.8)

Base: `odyssey/cappy-cap-jump-v2.7`
Archivo auditado: `mods/d_a_ply_methods.cpp`
Alcance: revisión estática del código fuente. No es una prueba de juego.

## Resumen

La rama ya contiene varios enlaces a estados nativos de SM64DS y prototipos Odyssey. No se debe reiniciar ni reemplazar ese trabajo. La prioridad es cerrar los huecos de integración, animación y verificación antes de comenzar reinos y jefes.

## Matriz de movimientos

| Movimiento | Evidencia en código | Evaluación actual |
|---|---|---|
| Caminar/correr/frenar | Estados y control de locomoción nativos del jugador | Base nativa disponible; adaptación de física Odyssey aún requiere calibración |
| Salto normal y combos | Estado nativo `St_Jump` y lógica de combo | Base conectada; no se ha verificado en ROM |
| Triple salto | Reutiliza el sistema nativo de combo de saltos | Parcial: requiere comprobar entradas, alturas y animaciones |
| Salto hacia atrás / lateral | Estados nativos `St_BackFlip` y `St_SideFlip` | Base disponible; fidelidad Odyssey pendiente |
| Salto largo | Entrada añadida en actualización del jugador y estado `St_LongJump` | Lógica conectada; sin prueba en juego |
| Salto de pared | Estado nativo `St_WallJump` | Base disponible; falta verificar encadenamiento y control |
| Dive | `St_Dive_Init` con main de deslizamiento abdominal nativo | Reutilización funcional a nivel de código; animación y control Odyssey pendientes |
| Ground Pound | Estado nativo, ataque/collision y ventana de salto posterior | Lógica extendida; falta probar impacto, recuperación y cancelación |
| Roll | Entrada abajo+jump, `BeginSliding(1)`, giro corporal temporal en `St_ButtSlide_Main` | Prototipo; usa clip de butt-slide de SM64DS, no una animación de roll |
| Cappy throw | Actor retail de gorra reutilizado, fases `0xc5` a `0xc8` | Prototipo de lanzamiento/retorno; apariencia y trayectoria requieren prueba |
| Cappy hover | Fase `0xc6` con temporizador | Prototipo |
| Cap Jump | Rebote al cruzar la altura de Cappy durante el descenso | Código añadido en V2.7; sin prueba en ROM |
| Captura Goomba | Colisión de Cappy, control del jugador y seguimiento del Goomba | Prototipo; IA y colisiones del actor aún necesitan endurecimiento |

## Hallazgos técnicos

1. El código de entrada de salto largo y roll está en la actualización del jugador, antes de ejecutar el main del estado actual.
2. El salto largo usa `data_ov002_0211055c`, cuyo estado enlaza con `St_LongJump_Init/Main`.
3. El roll no tiene un estado dedicado: entra al estado de butt-slide `data_ov002_02110334`. El bit alto de `mStateStep` habilita una rotación temporal y ajustes de columna/cabeza.
4. El propio comentario del roll confirma que la animación `0x41` sigue siendo el clip original de butt-slide. La rotación y el curl son una aproximación, no una animación BCA de Odyssey.
5. Dive usa `St_Dive_Init` y `St_StomachSlide_Main`; no debe confundirse con una animación de buceo ya recreada.
6. Ground Pound tiene un estado dedicado y una ventana de salto posterior; la duración y la respuesta deben verificarse en runtime.
7. Cappy usa el actor retail de Mario Cap como soporte. Eso evita crear un actor completamente nuevo por ahora, pero no demuestra que la presentación visual sea la de Cappy.
8. Las capturas no deben declararse completas: la captura Goomba es el único caso de captura con código específico confirmado en esta rama.

## Trabajo pendiente, en orden

### A. Cerrar movimientos de Mario
- Revisar y probar las transiciones entre salto normal, salto triple, salto largo, salto de pared, Dive, Ground Pound y roll.
- Sustituir la aproximación de roll por una animación propia compatible con el esqueleto real de Mario.
- Revisar recuperación, aterrizaje, cancelaciones y reinicio de rotaciones para evitar estados residuales.
- Calibrar aceleración, velocidad, gravedad y control aéreo sin alterar la física nativa fuera de los estados Odyssey.

### B. Cerrar Cappy
- Verificar visualmente lanzamiento, vuelo, hover, retorno y captura.
- Añadir rebote/Cap Bounce consistente y evitar activaciones repetidas accidentales.
- Separar la lógica de captura del comportamiento visual del actor.
- Verificar que el retorno restaure correctamente el control y las colisiones.

### C. Capturas
- Endurecer Goomba para que su IA normal no contradiga el control de captura.
- Añadir contratos de captura reutilizables y probar cada actor por separado.
- No anunciar Koopa, Bullet Bill, Lakitu, Chain Chomp o caja como capturables hasta que exista implementación comprobable.

### D. Verificación obligatoria
- Compilar el perfil modificado y comprobar límites del overlay del jugador.
- Probar en emulador: teclado/control, transiciones, colisiones, caídas, agua, pendientes y cambios de área.
- Probar en hardware DS cuando haya una ROM de prueba legítima y disponible.

## Limitaciones de esta auditoría

- Se inspeccionó el código fuente de la rama, no una ROM ejecutándose.
- No se compiló el overlay ni se verificó su tamaño final.
- No se verificaron animaciones en pantalla ni controles en emulador/hardware.
- Los nombres de movimientos en esta tabla describen el comportamiento pretendido o el estado enlazado, no una certificación de que estén terminados.

## Decisión de alcance

No comenzar todavía reinos ni jefes. Continuar con los movimientos y Cappy; después completar y verificar el sistema de capturas. La fase de mundos empieza únicamente cuando esos sistemas estén cerrados.
