<p><picture><source media="(max-width: 860px)" srcset=".github/img/portada-movil.svg"><img src=".github/img/portada.svg" width="100%" alt="Machine learning. Cuatro modelos buscaron un patrón en 40.000 incidencias. Aciertan lo mismo que quien contesta siempre igual."></picture></p>

**[El proyecto, en mi web](https://nicolasnavares.es/proyectos/machine-learning)** &nbsp;·&nbsp; [Los cuadernos](#los-cuadernos) &nbsp;·&nbsp; [Comprobarlo](#cómo-comprobarlo) &nbsp;·&nbsp; [English](#in-english)

Práctica final del módulo de machine learning del bootcamp de KeepCoding, de marzo de 2026. El curso daba los datos y la pregunta: ¿se puede adivinar si una incidencia acabó bloqueada, ignorada o solo registrada? Los cuadernos y las conclusiones son míos.

La respuesta es que no. Lo que me llevo es saber demostrarlo.

## Lo que pasó

<p><picture><source media="(max-width: 860px)" srcset=".github/img/memoria-movil.svg"><img src=".github/img/memoria.svg" width="100%" alt="Recordar no es aprender. Aciertos con casos ya vistos y con casos nuevos. Siempre lo mismo: 34 y 34 %. Regresión logística: 35 y 34. Árbol: 36 y 33. Vecinos más cercanos: 67 y 34. Random Forest: 100 y 33. El mismo, barajando las respuestas: 100 y 33."></picture></p>

El Random Forest se sabe de memoria las 32.000 incidencias que estudió. En las 8.000 que no había visto acierta una de cada tres, igual que quien contesta siempre lo mismo.

La última columna lo remata: barajé las respuestas al azar y las «aprendió» igual de bien.

## Por qué

En la práctica escribí: «es como si los datos se hubieran generado de forma aleatoria o sintética». Así es. Coinciden en columnas y en filas con los de [Incribo en Kaggle](https://www.kaggle.com/datasets/teamincribo/cyber-security-attacks), que los presenta como un conjunto sintético.

<table>
<tr>
<td width="50%" valign="top"><img src=".github/img/captura-histogramas.png" width="100%" alt="Dos histogramas del puerto de origen y de destino con las tres respuestas superpuestas, casi idénticas"><br><sub>Las tres respuestas, una encima de otra: no se separan</sub></td>
<td width="50%" valign="top"><img src=".github/img/captura-importancia.png" width="100%" alt="Importancia de cada columna según Random Forest: los puertos y la puntuación de anomalía salen arriba"><br><sub>Trampa: «importan» las de más valores distintos</sub></td>
</tr>
</table>

## Para qué me sirve en un SOC

Tres preguntas para cualquier herramienta que prometa clasificar alertas sola:

| Pregunta | Por qué |
|:--|:--|
| **¿Cuánto acierta con alertas que no ha visto?** | El 100 % de arriba no vale nada |
| **¿Y quien contesta siempre lo mismo?** | Si 95 de cada 100 alertas fueran falsas, decir siempre «falsa» acertaría el 95 % sin detectar nada |
| **¿De dónde salen los datos?** | Con datos inventados se aprende el invento |

## Los cuadernos

| Cuaderno | Qué hay |
|:--|:--|
| [**Básica**](Practica_Machine_Basica.ipynb) | Mirar los datos, prepararlos y probar vecinos más cercanos y regresión logística |
| [**Avanzada**](Practica_Machine_Avanzada.ipynb) | Además, árbol de decisión, Random Forest, importancia de cada columna y la misma prueba con la gravedad |

De 25 columnas usé 14. Separé el 80 % para estudiar y el 20 % para examinar, con las tres respuestas en la misma proporción.

## Lo que haría distinto

- **Empezar por quien contesta siempre lo mismo.** Es la nota que hay que superar, y no la puse.
- **Fijar el azar del Random Forest.** Cada vez da algo distinto: en mi texto pone 60 árboles y 33,2 %, en el resultado guardado 110 y 33,8 %, y al repetirlo han salido 80 y 34,1 %. No cambia la conclusión, pero así nadie puede repetirlo igual.
- **Resumir columnas antes de quitarlas.** Quité la hora, el lugar y las IP por tener demasiados valores. Ahora las he mirado resumidas y tampoco dicen nada.
- **No numerar los textos sin más.** Convertí ICMP, TCP y UDP en 0, 1 y 2, y a un modelo que mide distancias eso le inventa un orden.

## Cómo comprobarlo

```bash
pip install -r requirements.txt
python comprobar.py
```

```text
                             ya vistas   nuevas
Contestar siempre lo mismo       33.8%    33.8%
KNN, 2 vecinos                   66.7%    33.8%
Regresión logística              34.5%    33.7%
Árbol, 5 niveles                 35.6%    33.4%
Random Forest, 110 árboles      100.0%    32.9%
  con respuestas barajadas      100.0%    32.8%

Columnas y datos derivados que he mirado: 24
Con relación con la respuesta:            0
La que más se acerca:                     Packet Type, p = 0.034 (el límite es 0.0021)
```

Los datos son de Incribo, con licencia Apache 2.0.

## In English

<details>
<summary><b>Machine learning on 40,000 security incidents: proving there is nothing to learn</b><br></summary>
<br>

Final assignment of the machine learning module at KeepCoding's cybersecurity bootcamp, March 2026. The course provided the data and the question: can you predict whether an incident was blocked, ignored or just logged? The notebooks and conclusions are mine.

The answer is no. Four models score about 33 % on unseen incidents, the same as always giving the same answer. A Random Forest memorises 100 % of the training set, and does exactly the same when the answers are shuffled at random.

I wrote at the time that the data looked randomly generated. It is: it matches Incribo's Kaggle dataset, which its authors describe as synthetic.

What I take to a SOC: ask any tool that claims to triage alerts how it does on alerts it has never seen, how that compares with always giving the same answer, and where its data came from.

`comprobar.py` reproduces the table above and tests 24 columns and derived fields against the answer. None is related to it.

</details>

<br>

<a href="https://nicolasnavares.es"><picture><source media="(max-width: 860px)" srcset=".github/img/pie-movil.svg"><img src=".github/img/pie.svg" width="100%" alt="Nicolás Navares, analista de ciberseguridad junior. Busco mi primer puesto en un SOC o en un Blue Team. nicolasnavares.es"></picture></a>
