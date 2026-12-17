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
```

## Estructura del proyecto
```

├── bin/                                       # Scripts de ejecución, análisis y configuración
│   ├── __init__.py
│   ├── check_config_json.py                   # Validación del archivo de configuración JSON
│   ├── compute_kpis.py                        # Cálculo de KPIs de las simulaciones
│   ├── config.json                            # Parámetros principales de simulación
│   ├── extract_config_json.py                 # Extracción de configuraciones
│   ├── mergeLogs.py                           # Fusión de archivos de registro (logs)
│   ├── multicast.py                           # Lógica/pruebas de tráfico multicast
│   ├── plot.py                                # Generación de gráficos de resultados
│   └── runSim.py                              # Script principal para ejecutar el simulador
├── gui/                                       # Interfaz gráfica web (backend + frontend compilado)
│   ├── backend/
│   │   ├── test/                              # Pruebas unitarias del backend
│   │   │   ├── __init__.py
│   │   │   ├── test_log_notification.py
│   │   │   └── test_sim.py
│   │   ├── __init__.py
│   │   ├── __main__.py
│   │   ├── get_git_info                       # Utilidad para obtener información de Git
│   │   ├── routes.py                          # Rutas/endpoints de la API del backend
│   │   ├── sim.py                             # Gestión de simulaciones desde la GUI
│   │   ├── start                              # Script de inicio (ejecutable)
│   │   ├── start.py
│   │   └── utils.py
│   ├── dist/                                  # Frontend compilado para distribución
│   │   ├── css/
│   │   │   └── chunk-vendors.ab070236.css
│   │   ├── js/
│   │   │   ├── app.1eb97c2e.js
│   │   │   ├── app.1eb97c2e.js.map
│   │   │   ├── chunk-vendors.3fc01c7e.js
│   │   │   └── chunk-vendors.3fc01c7e.js.map
│   │   ├── favicon.ico
│   │   └── index.html                         # Punto de entrada de la interfaz web
│   ├── backend.config.json                    # Configuración específica del backend
│   ├── LICENSE
│   └── WEBAPP_COMMIT_INFO.txt                 # Referencia del commit de la webapp
├── SimEngine/                                 # Motor central del simulador (6TiSCH / RPL / TSCH)
│   ├── Mote/                                  # Modelado y pila de protocolos de cada nodo (mote)
│   │   ├── __init__.py
│   │   ├── app.py
│   │   ├── Mote.py
│   │   ├── MoteDefines.py
│   │   ├── radio.py
│   │   ├── rpl.py
│   │   ├── secjoin.py
│   │   ├── sf.py
│   │   ├── sixlowpan.py
│   │   ├── sixp.py
│   │   ├── trickle_timer.py
│   │   └── tsch.py
│   ├── __init__.py
│   ├── Connectivity.py                        # Gestión de conectividad y topología de red
│   ├── SimConfig.py                           # Lectura y manejo de configuración del motor
│   ├── SimEngine.py                           # Núcleo de eventos discretos
│   ├── SimLog.py                              # Sistema de registro de eventos de simulación
│   └── SimSettings.py                         # Ajustes globales de la simulación
├── tests/                                     # Suite completa de pruebas (pytest)
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_app.py
│   ├── test_check_config_json.py
│   ├── test_compute_kpis.py
│   ├── test_connectivity_k7.py
│   ├── test_connectivity.py
│   ├── test_discreteeventengine.py
│   ├── test_dummy.py
│   ├── test_fixture.py
│   ├── test_fragmentation.py
│   ├── test_mote_addr.py
│   ├── test_random_seed.py
│   ├── test_rpl_of_best_link_pdr.py
│   ├── test_rpl.py
│   ├── test_runsim.py
│   ├── test_scenario.py
│   ├── test_secjoin.py
│   ├── test_sf.py
│   ├── test_sim_config.py
│   ├── test_singleton.py
│   ├── test_sixp.py
│   ├── test_trickle_timer.py
│   ├── test_tsch_clock.py
│   ├── test_tsch_slotframe.py
│   ├── test_tsch.py
│   └── test_utils.py
├── traces/                                    # Trazas reales de red para conectividad
│   └── grenoble.k7.gz
├── .gitignore                                 # Reglas de exclusión (temporales, datos y cachés)
├── bitbucket-pipelines.yml                    # Configuración de CI/CD en Bitbucket
├── Jenkinsfile                                # Pipeline de integración continua en Jenkins
├── LICENSE                                    # Licencia del proyecto
├── README.md                                  # Documentación principal del repositorio
└── requirements.txt                           # Dependencias de Python
```[cite: 1, 2, 3, 4]
