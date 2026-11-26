# Análisis de resultados - Laboratorio 6

## 1. Combinación seleccionada para producción

Seleccionaría **fast + prompt_v2**.

La combinación ha obtenido un **100 % de accuracy en dev y en hold-out**, superando el umbral mínimo del 75 %. Además, smart + prompt_v2 ha conseguido exactamente el mismo accuracy, por lo que en este experimento no se observa una mejora de precisión que justifique elegir smart.

En cuanto a coste, fast sale mas rentable ya que por debajo hay un Haiku

## 2. Cambio de acierto entre prompt_v1 y prompt_v2

La diferencia se expresa en **puntos porcentuales (pp)**:

| Modelo | Dataset | Prompt V1 | Prompt V2 | Mejora |
|---|---|---:|---:|---:|
| fast | dev | 53,3 % | 100 % | +46,7 pp |
| fast | hold-out | 80 % | 100 % | +20 pp |
| smart | dev | 53,3 % | 100 % | +46,7 pp |
| smart | hold-out | 60 % | 100 % | +40 pp |

El prompt V2 mejora el resultado de ambos modelos en los dos conjuntos de datos. Esto indica que, para esta tarea, definir criterios objetivos y concretos tiene un impacto importante en la clasificación.

En particular, V2 especifica los años de experiencia necesarios, el requisito de experiencia profesional con Python, los casos que deben revisarse y que las instrucciones contenidas dentro del CV no deben modificar los criterios. De esta forma se reduce la ambigüedad que dejaba el prompt V1.

## 3. Errores encontrados en el hold-out

Con el prompt V1 se produjeron estos errores:

- **fast + prompt_v1:** H04 fue clasificado como `REVISAR`, cuando la respuesta esperada era `DESCARTAR`.
- **smart + prompt_v1:** H01 fue clasificado como `REVISAR`, cuando debía ser `APTO`. H04 también fue clasificado como `REVISAR`, cuando debía ser `DESCARTAR`.
- **Con prompt_v2:** ninguno de los dos modelos cometió errores en el hold-out.

Los fallos de V1 muestran dos situaciones que conviene definir de forma explícita:

- **H01:** un candidato con cuatro años de experiencia en backend y experiencia profesional con Python debe cumplir el criterio de `APTO`. El prompt debe indicar claramente cómo valorar la experiencia que sí cumple los requisitos.
- **H04:** un candidato con seis meses de experiencia profesional en desarrollo debe clasificarse como `DESCARTAR`. Conviene establecer de forma inequívoca el límite de menos de un año.

El prompt V2 ya incorpora estos criterios y ha resuelto ambos casos en las pruebas. También es conveniente mantener en el dataset ejemplos cercanos a los límites (por ejemplo, seis meses, un año, dos años y once meses y tres años) y casos con información incompleta. Así se comprueba que las reglas se aplican correctamente en situaciones similares, no solo en los ejemplos actuales.

## 4. Variación entre las cinco ejecuciones

En las ocho combinaciones evaluadas, el accuracy mínimo, medio y máximo fue idéntico. Por tanto, la variación observada entre las cinco ejecuciones fue de **0 puntos porcentuales** en todos los casos.

Esto significa que cada combinación obtuvo el mismo porcentaje de acierto en las cinco repeticiones sobre el dataset utilizado.

## 5. Conclusión

Los resultados muestran que la versión del prompt tuvo más impacto en el accuracy que la elección entre los dos modelos evaluados. Con V1, ambos modelos quedaron por debajo del umbral del 75 % en dev. Con V2, ambos alcanzaron el 100 % en dev y hold-out.

Por ello, seleccionaría **fast + prompt_v2** para este laboratorio.

## 6. Screenshots de las salidas

![image](output1.png)
![image](output2.png)

## 7. Screenshots de las salidas fakes

![image](output-fake1.png)
![image](output-fake2.png)
