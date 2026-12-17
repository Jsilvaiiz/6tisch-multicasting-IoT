# Reenvío Multicast y Planificación Autónoma en Redes Industriales 6TiSCH

> **Proyecto de Tesis de Magíster**  
> **Estudiante:** Joaquín Silva • **Profesor Guía:** Diego Dujovne  
> **Universidad Diego Portales, Santiago, Chile**  
> _Seminario II · 2026_

## Resumen Ejecutivo

Este repositorio contiene un **simulador 6TiSCH modificado** para evaluar el desempeño de tres protocolos de reenvío multicast sobre RPL en modo de almacenamiento (**SMRF**, **BMRF** y **MBMRF**) bajo la planificación autónoma **MSF**. Se comparan métricas de PDR multicast, retardo al último suscriptor, energía por nodo y equidad de Jain en una red de 30 nodos con slotframe de 101 slots y 16 canales.

**Resultados preliminares (30 repeticiones por protocolo):**

| Protocolo | PDR multicast (%) | Retardo al último (s) | Energía por nodo (u.c.) | Equidad de Jain |
|---|---|---|---|---|
| SMRF | 22,81 ± 5,18 | 0,796 ± 0,067 | 357,5 ± 35,9 | 0,7010 ± 0,0514 |
| BMRF | 43,93 ± 7,39 | 4,121 ± 2,505 | 390,5 ± 43,0 | 0,6517 ± 0,0488 |
| MBMRF | 45,81 ± 8,12 | 4,426 ± 2,438 | 394,3 ± 41,2 | 0,6506 ± 0,0761 |


**Específicos (etapa actual):**
- Medir PDR multicast y retardo al último suscriptor de SMRF, BMRF y MBMRF bajo MSF.
- Cuantificar energía por nodo y equidad de Jain.
- Explicar diferencias a partir de asignación de celdas, causas de descarte y estado de unión.

## Modificaciones al Simulador

Este fork de [6tisch/simulator](https://bitbucket.org/6tisch/simulator) incluye modificaciones en:
- `SimEngine/`: implementación de SMRF, BMRF y MBMRF sobre MSF.
- `bin/`: configuración de simulaciones para los tres protocolos.
- `gui/`: artefactos de la interfaz web adaptados.

## Cómo Reproducir

```bash
# Clonar este fork
git clone https://github.com/Jsilvaiiz/6tisch-multicasting-IoT.git
cd 6tisch-multicasting-IoT

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar simulación (configurar bin/config.json según protocolo)
cd bin
python runSim.py
