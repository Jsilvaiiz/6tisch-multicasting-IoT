import glob
import json
import math
import os
from collections import defaultdict

CARPETAS_SIM = [
    r"simData\20261127-015953-260",
    r"simData\20261127-015953-269",
    r"simData\20261127-015953-272",
    r"simData\20261127-015953-285",
]
SLOT_DURATION = 0.010

COSTO_TX_DATA  = 1.0
COSTO_RX_DATA  = 0.8
COSTO_IDLE_RX  = 0.3

def analizar_protocolo(archivos):
    suscriptores_por_run = defaultdict(set)
    tx_por_run           = defaultdict(dict)
    rx_por_run           = defaultdict(lambda: defaultdict(dict))
    energia_por_run      = defaultdict(lambda: defaultdict(float))
    descartes_por_run    = defaultdict(lambda: defaultdict(int))

    for archivo in archivos:
        with open(archivo, "r") as f:
            for linea in f:
                try:
                    ev = json.loads(linea)
                except ValueError:
                    continue

                run_id  = ev.get("_run_id", 0)
                mote_id = ev.get("_mote_id")
                tipo    = ev.get("_type")
                asn     = ev.get("_asn", 0)

                if tipo == "app.tx":
                    pkt = ev["packet"]
                    if pkt.get("type") == "MCAST_SUBSCRIBE":
                        suscriptores_por_run[run_id].add(mote_id)
                    else:
                        clave = (pkt["net"]["srcIp"], pkt["app"]["appcounter"])
                        tx_por_run[run_id][clave] = pkt["app"]["timestamp"]

                elif tipo == "app.rx":
                    pkt = ev["packet"]
                    clave = (pkt["net"]["srcIp"], pkt["app"]["appcounter"])
                    if mote_id not in rx_por_run[run_id][clave]:
                        rx_por_run[run_id][clave][mote_id] = asn

                elif tipo == "tsch.txdone":
                    energia_por_run[run_id][mote_id] += COSTO_TX_DATA

                elif tipo == "tsch.rxdone":
                    if ev.get("packet") is not None:
                        energia_por_run[run_id][mote_id] += COSTO_RX_DATA
                    else:
                        energia_por_run[run_id][mote_id] += COSTO_IDLE_RX

                elif tipo == "packet_dropped":
                    razon = ev.get("reason") or ev.get("drop_reason") or "other"
                    descartes_por_run[run_id][razon] += 1

    pdrs, retardos_ultimo, energias_totales, jains = [], [], [], []
    descartes_totales = defaultdict(list)

    for run_id, pkts_tx in tx_por_run.items():
        subs = suscriptores_por_run[run_id]
        if not subs or not pkts_tx:
            continue

        entregados = 0
        esperados  = len(pkts_tx) * len(subs)
        latencias_run = []

        for clave, asn_tx in pkts_tx.items():
            recepciones = rx_por_run[run_id].get(clave, {})
            recibidos_subs = {m: t for m, t in recepciones.items() if m in subs}
            entregados += len(recibidos_subs)

            if recibidos_subs:
                ultimo_asn = max(recibidos_subs.values())
                latencias_run.append((ultimo_asn - asn_tx) * SLOT_DURATION)

        pdrs.append((entregados / float(esperados)) * 100.0)
        if latencias_run:
            retardos_ultimo.append(sum(latencias_run) / len(latencias_run))

        consumos = list(energia_por_run[run_id].values())
        if consumos:
            energias_totales.append(sum(consumos) / len(consumos))
            suma_e  = sum(consumos)
            suma_e2 = sum(e * e for e in consumos)
            if suma_e2 > 0:
                jains.append((suma_e ** 2) / (len(consumos) * suma_e2))

        for razon, cantidad in descartes_por_run[run_id].items():
            descartes_totales[razon].append(cantidad)

    def resumen(lista):
        if not lista:
            return (0.0, 0.0)
        media = sum(lista) / len(lista)
        desv  = math.sqrt(sum((x - media) ** 2 for x in lista) / len(lista))
        return (media, desv)

    num_runs = len(pdrs)
    resumen_descartes = {}
    for razon, valores in descartes_totales.items():
        # Rellenar con 0 las corridas donde esa razón tuvo 0 descartes
        valores_completos = valores + [0] * (num_runs - len(valores))
        resumen_descartes[razon] = resumen(valores_completos)

    return {
        "runs": num_runs,
        "pdr": resumen(pdrs),
        "retardo_ultimo_s": resumen(retardos_ultimo),
        "energia_nodo": resumen(energias_totales),
        "jain_fairness": resumen(jains),
        "descartes": resumen_descartes,
    }

if __name__ == "__main__":
    print(f"{'Protocolo':<10} | {'Runs':<4} | {'PDR (%)':<15} | {'Retardo Último (s)':<20} | {'Energía/Nodo':<16} | {'Equidad Jain':<14}")
    print("-" * 92)
    resultados_globales = {}

    for proto in ["SMRF", "BMRF", "MBMRF"]:
        archivos = []
        for carpeta in CARPETAS_SIM:
            patron = os.path.join(carpeta, f"*multicast_protocol_{proto}", "output_cpu*.dat")
            archivos.extend(glob.glob(patron))
        res = analizar_protocolo(archivos)
        resultados_globales[proto] = res
        print(
            f"{proto:<10} | {res['runs']:<4} | "
            f"{res['pdr'][0]:6.2f} ± {res['pdr'][1]:5.2f} | "
            f"{res['retardo_ultimo_s'][0]:8.3f} ± {res['retardo_ultimo_s'][1]:7.3f} | "
            f"{res['energia_nodo'][0]:7.1f} ± {res['energia_nodo'][1]:5.1f} | "
            f"{res['jain_fairness'][0]:6.4f} ± {res['jain_fairness'][1]:6.4f}"
        )

    print("\n--- DESGLOSE DE DESCARTES POR CORRIDA (Promedio ± Desv. Est. en 30 runs) ---")
    todas_razones = sorted({r for res in resultados_globales.values() for r in res["descartes"].keys()})
    for proto in ["SMRF", "BMRF", "MBMRF"]:
        descartes = resultados_globales[proto]["descartes"]
        detalle = " | ".join(
            f"{r}: {descartes.get(r, (0.0, 0.0))[0]:.1f} ± {descartes.get(r, (0.0, 0.0))[1]:.1f}"
            for r in todas_razones
        )
        print(f"{proto:<10} -> {detalle if detalle else 'Sin eventos packet_dropped registrados'}")