#!/usr/bin/env python3
"""Build the Fisiopatologia interactive study guide."""

from __future__ import annotations

import html
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "build" / "manifest_unique.json"
TEXTS_DIR = ROOT / "build" / "texts"
OUT = ROOT / "index.html"


def sec(num: str, title: str, blocks: list[tuple[str, str, list[str] | list[list[str]]]]) -> dict:
    return {"num": num, "title": title, "content": blocks}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def clean_title(title: str) -> str:
    title = re.sub(r"\s+", " ", title).strip()
    title = title.replace("RESUMEN", "Resumen")
    return title


def load_docs() -> tuple[dict[str, list[dict]], list[dict]]:
    docs = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else []
    by_unit: dict[str, list[dict]] = defaultdict(list)
    directos: list[dict] = []
    for doc in docs:
        title = clean_title(doc["title"])
        item = {
            "title": title,
            "path": doc["path"],
            "size_mb": round(doc["size"] / 1024 / 1024, 2),
            "chars": doc.get("chars", 0),
        }
        match = re.match(r"U(\d+)\b", title, re.I)
        if match:
            by_unit[f"U{int(match.group(1))}"].append(item)
        elif title.lower().startswith("diapositivas"):
            directos.append(item)
        else:
            by_unit["Otros"].append(item)
    return by_unit, directos


DOCS_BY_UNIT, DIRECTOS = load_docs()


UNITS = [
    {
        "code": "U1",
        "emoji": "🧫",
        "title": "Estructura y organización general del organismo",
        "desc": "Niveles de organización, célula, tejidos, homeostasis y bases anatomofisiológicas.",
        "sections": [
            sec("1.1", "Organización del cuerpo humano", [
                ("Niveles de organización", "flow", [
                    "Nivel químico: bioelementos y biomoléculas que forman las estructuras celulares.",
                    "Nivel celular: unidad estructural y funcional de los seres vivos.",
                    "Nivel tisular: agrupaciones celulares especializadas con una función común.",
                    "Órganos, aparatos y sistemas: integración funcional para mantener la vida.",
                    "Organismo completo: resultado coordinado de todos los sistemas.",
                ]),
                ("Conceptos base", "", [
                    "La anatomía estudia la estructura; la fisiología estudia la función.",
                    "La fisiopatología relaciona las alteraciones estructurales y funcionales con la enfermedad.",
                    "La homeostasis es el mantenimiento de condiciones internas relativamente constantes.",
                ]),
            ]),
            sec("1.2", "La célula como unidad funcional", [
                ("Estructuras celulares clave", "grid2", [
                    ["Membrana plasmática", "Delimita la célula, regula el intercambio y permite comunicación celular."],
                    ["Núcleo", "Contiene el material genético y dirige la actividad celular."],
                    ["Mitocondrias", "Producen ATP mediante respiración celular."],
                    ["Retículo y Golgi", "Sintetizan, modifican y transportan proteínas y lípidos."],
                ]),
                ("Funciones celulares", "", [
                    "Nutrición, relación, reproducción, diferenciación y apoptosis.",
                    "La lesión celular aparece cuando el estímulo supera la capacidad de adaptación.",
                ]),
            ]),
            sec("1.3", "Tejidos y equilibrio interno", [
                ("Tipos de tejidos", "table", [
                    ["Tejido", "Función principal", "Ejemplos"],
                    ["Epitelial", "Protección, absorción, secreción", "Piel, mucosas, glándulas"],
                    ["Conectivo", "Soporte, defensa, reserva", "Hueso, cartílago, sangre, adiposo"],
                    ["Muscular", "Contracción y movimiento", "Esquelético, cardíaco, liso"],
                    ["Nervioso", "Recepción y transmisión de señales", "Neuronas y neuroglía"],
                ]),
                ("Homeostasis", "", [
                    "Depende de sistemas de regulación, receptores, centros integradores y efectores.",
                    "Los mecanismos de retroalimentación negativa corrigen desviaciones del equilibrio.",
                ]),
            ]),
        ],
        "key": [
            "Fisiopatología = estudio de cómo una alteración funcional o estructural produce enfermedad.",
            "La célula es la unidad básica y sus orgánulos sostienen metabolismo, síntesis y comunicación.",
            "La homeostasis mantiene el medio interno; su pérdida favorece la enfermedad.",
        ],
    },
    {
        "code": "U2",
        "emoji": "🩺",
        "title": "Proceso de desarrollo de la enfermedad",
        "desc": "Salud, enfermedad, lesión celular, fases, signos, síntomas, diagnóstico y tratamiento.",
        "sections": [
            sec("2.1", "Salud, enfermedad y patogenia", [
                ("Conceptos esenciales", "", [
                    "La enfermedad es una alteración del estado fisiológico que rompe el equilibrio del organismo.",
                    "La etiología estudia las causas; la patogenia explica cómo se desarrolla el proceso.",
                    "La clínica reúne signos, síntomas y evolución del paciente.",
                ]),
                ("Curso de la enfermedad", "flow", [
                    "Periodo de latencia o incubación: no siempre hay manifestaciones evidentes.",
                    "Periodo prodrómico: síntomas generales e inespecíficos.",
                    "Periodo clínico: aparecen signos y síntomas característicos.",
                    "Resolución, cronicidad, complicación o muerte.",
                ]),
            ]),
            sec("2.2", "Lesión y adaptación celular", [
                ("Respuesta celular", "table", [
                    ["Respuesta", "Descripción", "Ejemplo"],
                    ["Hipertrofia", "Aumento del tamaño celular", "Músculo por sobrecarga"],
                    ["Hiperplasia", "Aumento del número de células", "Epitelio estimulado hormonalmente"],
                    ["Atrofia", "Disminución del tamaño o función", "Desuso, isquemia"],
                    ["Metaplasia", "Cambio reversible de un tipo celular por otro", "Epitelio respiratorio irritado"],
                ]),
                ("Lesión irreversible", "", [
                    "Si el daño supera la capacidad adaptativa aparece necrosis o apoptosis.",
                    "La necrosis suele asociarse a inflamación; la apoptosis es muerte celular programada.",
                ]),
            ]),
            sec("2.3", "Diagnóstico y tratamiento", [
                ("Lenguaje clínico", "grid2", [
                    ["Signo", "Manifestación objetiva observable o medible."],
                    ["Síntoma", "Manifestación subjetiva referida por el paciente."],
                    ["Síndrome", "Conjunto de signos y síntomas relacionados."],
                    ["Pronóstico", "Predicción de evolución probable de la enfermedad."],
                ]),
                ("Abordaje terapéutico", "", [
                    "Puede ser etiológico, sintomático, preventivo, paliativo o rehabilitador.",
                    "El diagnóstico integra anamnesis, exploración física, pruebas complementarias y juicio clínico.",
                ]),
            ]),
        ],
        "key": [
            "Etiología = causa; patogenia = mecanismo de desarrollo; clínica = manifestaciones.",
            "La lesión celular puede ser reversible o irreversible según intensidad y duración del estímulo.",
            "Signos son objetivos; síntomas son subjetivos.",
        ],
    },
    {
        "code": "U3",
        "emoji": "🛡️",
        "title": "Sistema inmunitario y sus trastornos",
        "desc": "Inmunidad innata y adaptativa, células inmunológicas, HLA, hipersensibilidad y autoinmunidad.",
        "sections": [
            sec("3.1", "Defensas del organismo", [
                ("Inmunidad innata y adaptativa", "table", [
                    ["Tipo", "Características", "Componentes"],
                    ["Innata", "Rápida, inespecífica, sin memoria", "Barreras, fagocitos, complemento, inflamación"],
                    ["Adaptativa", "Específica, más lenta, con memoria", "Linfocitos B, linfocitos T, anticuerpos"],
                ]),
                ("Células principales", "", [
                    "Neutrófilos: fagocitosis en infecciones bacterianas agudas.",
                    "Macrófagos: fagocitosis, presentación antigénica y secreción de mediadores.",
                    "Linfocitos B: producción de anticuerpos.",
                    "Linfocitos T: coordinación y citotoxicidad celular.",
                ]),
            ]),
            sec("3.2", "Antígenos, anticuerpos y HLA", [
                ("Respuesta específica", "", [
                    "Un antígeno es una sustancia capaz de desencadenar respuesta inmunitaria.",
                    "Los anticuerpos reconocen antígenos y facilitan neutralización, opsonización o activación del complemento.",
                    "El complejo mayor de histocompatibilidad participa en la presentación antigénica.",
                ]),
                ("Inmunoglobulinas", "grid2", [
                    ["IgG", "Más abundante en plasma; atraviesa placenta."],
                    ["IgM", "Primera respuesta humoral; forma pentamérica."],
                    ["IgA", "Defensa en mucosas y secreciones."],
                    ["IgE", "Alergia y defensa frente a parásitos."],
                ]),
            ]),
            sec("3.3", "Trastornos inmunitarios", [
                ("Alteraciones", "table", [
                    ["Trastorno", "Idea clave", "Ejemplo"],
                    ["Hipersensibilidad", "Respuesta exagerada que produce daño", "Alergia, anafilaxia"],
                    ["Autoinmunidad", "Respuesta contra antígenos propios", "Lupus, artritis reumatoide"],
                    ["Inmunodeficiencia", "Respuesta insuficiente", "VIH, déficits congénitos"],
                    ["Rechazo", "Respuesta contra tejido trasplantado", "Rechazo de injerto"],
                ]),
            ]),
        ],
        "key": [
            "Inmunidad innata: rápida e inespecífica; adaptativa: específica y con memoria.",
            "Anticuerpos e HLA son claves en reconocimiento y presentación antigénica.",
            "Hipersensibilidad, autoinmunidad e inmunodeficiencia son grandes patrones de alteración inmunitaria.",
        ],
    },
    {
        "code": "U4",
        "emoji": "🦠",
        "title": "Infección y enfermedades infecciosas",
        "desc": "Agentes infecciosos, cadena epidemiológica, respuesta inflamatoria, COVID-19 y tratamiento.",
        "sections": [
            sec("4.1", "Proceso infeccioso", [
                ("Cadena infecciosa", "flow", [
                    "Agente infeccioso: bacteria, virus, hongo, parásito o prión.",
                    "Reservorio y fuente de infección.",
                    "Puerta de salida, vía de transmisión y puerta de entrada.",
                    "Huésped susceptible condicionado por edad, inmunidad y comorbilidades.",
                ]),
                ("Colonización vs infección", "", [
                    "Colonización: presencia de microorganismos sin daño evidente.",
                    "Infección: multiplicación del agente con respuesta del huésped y posible lesión.",
                    "Enfermedad infecciosa: infección con manifestaciones clínicas.",
                ]),
            ]),
            sec("4.2", "Inflamación y respuesta sistémica", [
                ("Inflamación", "grid2", [
                    ["Rubor", "Aumento del flujo sanguíneo local."],
                    ["Calor", "Vasodilatación y metabolismo local."],
                    ["Tumor", "Edema por aumento de permeabilidad."],
                    ["Dolor", "Mediadores químicos y presión tisular."],
                ]),
                ("Evolución", "", [
                    "La infección puede ser local, sistémica, aguda, crónica, oportunista o nosocomial.",
                    "La sepsis es una respuesta sistémica desregulada frente a la infección.",
                ]),
            ]),
            sec("4.3", "Tratamiento y prevención", [
                ("Medidas terapéuticas", "", [
                    "Antibióticos para bacterias, antivirales para virus, antifúngicos para hongos y antiparasitarios según agente.",
                    "El uso racional evita resistencias y selecciona el tratamiento según sospecha clínica, cultivo y antibiograma.",
                    "La prevención combina vacunación, higiene, aislamiento, esterilización y control epidemiológico.",
                ]),
                ("COVID-19", "", [
                    "SARS-CoV-2 entra por vías respiratorias y puede producir respuesta inflamatoria sistémica.",
                    "Sus manifestaciones combinan daño respiratorio, alteraciones inmunes y complicaciones vasculares.",
                ]),
            ]),
        ],
        "key": [
            "No toda colonización implica enfermedad; infección exige multiplicación y respuesta del huésped.",
            "La cadena epidemiológica permite identificar puntos de prevención.",
            "El tratamiento antimicrobiano debe ajustarse al agente y evitar resistencias.",
        ],
    },
    {
        "code": "U5",
        "emoji": "🎗️",
        "title": "Desarrollo tumoral y cáncer",
        "desc": "Neoplasias, benignidad y malignidad, carcinogénesis, gradación, metástasis y tratamiento.",
        "sections": [
            sec("5.1", "Neoplasias y crecimiento tumoral", [
                ("Conceptos", "", [
                    "Una neoplasia es una proliferación celular anormal, autónoma y persistente.",
                    "Tumor benigno: crecimiento localizado, bien delimitado, sin invasión ni metástasis.",
                    "Tumor maligno: invade tejidos, puede metastatizar y comprometer la vida.",
                ]),
                ("Diferencias principales", "table", [
                    ["Criterio", "Benigno", "Maligno"],
                    ["Crecimiento", "Lento y expansivo", "Rápido e infiltrativo"],
                    ["Diferenciación", "Bien diferenciado", "Variable o anaplásico"],
                    ["Metástasis", "No", "Puede presentarse"],
                    ["Recidiva", "Menos frecuente", "Más frecuente"],
                ]),
            ]),
            sec("5.2", "Carcinogénesis", [
                ("Bases moleculares", "flow", [
                    "Iniciación: daño genético inicial.",
                    "Promoción: expansión de células alteradas.",
                    "Progresión: acumulación de mutaciones, invasión y agresividad.",
                ]),
                ("Genes implicados", "grid2", [
                    ["Protooncogenes", "Estimulan crecimiento normal; al mutar pueden volverse oncogenes."],
                    ["Genes supresores", "Frenan proliferación o inducen reparación/apoptosis."],
                    ["Genes reparadores", "Corrigen errores del ADN; su fallo aumenta mutaciones."],
                    ["Angiogénesis", "Formación de vasos para nutrir el tumor."],
                ]),
            ]),
            sec("5.3", "Grado, estadio y tratamiento", [
                ("Clasificación", "", [
                    "El grado valora diferenciación celular y agresividad microscópica.",
                    "El estadio valora extensión anatómica mediante sistemas como TNM.",
                    "La metástasis ocurre por vía linfática, sanguínea o siembra en cavidades.",
                ]),
                ("Tratamiento", "", [
                    "Cirugía, radioterapia, quimioterapia, hormonoterapia, inmunoterapia y terapias dirigidas.",
                    "La elección depende del tipo tumoral, estadio, estado general y biomarcadores.",
                ]),
            ]),
        ],
        "key": [
            "Benigno no invade ni metastatiza; maligno invade y puede diseminarse.",
            "Cáncer aparece por acumulación de alteraciones genéticas y fallos de control celular.",
            "Grado describe agresividad microscópica; estadio describe extensión.",
        ],
    },
    {
        "code": "U6",
        "emoji": "🫁",
        "title": "Fisiopatología del aparato respiratorio",
        "desc": "Ventilación, intercambio gaseoso, insuficiencia respiratoria, EPOC, asma y patologías respiratorias.",
        "sections": [
            sec("6.1", "Fisiología respiratoria", [
                ("Proceso respiratorio", "flow", [
                    "Ventilación: entrada y salida de aire.",
                    "Difusión alveolocapilar: intercambio de O2 y CO2.",
                    "Perfusión: flujo sanguíneo pulmonar.",
                    "Transporte sanguíneo de gases y regulación por centros respiratorios.",
                ]),
                ("Conceptos funcionales", "", [
                    "La relación ventilación/perfusión es esencial para oxigenación adecuada.",
                    "Hipoxemia es disminución de O2 en sangre; hipoxia es déficit de O2 tisular.",
                ]),
            ]),
            sec("6.2", "Alteraciones ventilatorias", [
                ("Patrones", "table", [
                    ["Patrón", "Mecanismo", "Ejemplos"],
                    ["Obstructivo", "Dificultad para expulsar aire", "Asma, EPOC"],
                    ["Restrictivo", "Disminución de expansión pulmonar", "Fibrosis, deformidades torácicas"],
                    ["Vascular", "Alteración de perfusión", "Embolia pulmonar"],
                    ["Intercambio", "Daño alveolocapilar", "Edema, neumonía"],
                ]),
            ]),
            sec("6.3", "Patologías frecuentes", [
                ("Asma y EPOC", "grid2", [
                    ["Asma", "Inflamación crónica, hiperreactividad bronquial y broncoconstricción reversible."],
                    ["EPOC", "Limitación crónica al flujo aéreo, asociada con tabaco y daño irreversible."],
                    ["Neumonía", "Infección del parénquima pulmonar con exudado alveolar."],
                    ["Insuficiencia respiratoria", "Fracaso para mantener oxigenación y/o eliminación de CO2."],
                ]),
            ]),
        ],
        "key": [
            "Ventilación, difusión y perfusión deben coordinarse para oxigenar la sangre.",
            "Obstructivo = dificultad para sacar aire; restrictivo = dificultad para expandir el pulmón.",
            "Insuficiencia respiratoria puede ser hipoxémica, hipercápnica o mixta.",
        ],
    },
    {
        "code": "U7",
        "emoji": "🧠",
        "title": "Sistema nervioso y órganos de los sentidos",
        "desc": "Neurona, sinapsis, SNC/SNP, alteraciones neurológicas y fisiopatología sensorial.",
        "sections": [
            sec("7.1", "Organización nerviosa", [
                ("Estructuras", "", [
                    "El sistema nervioso central incluye encéfalo y médula espinal.",
                    "El sistema nervioso periférico conecta receptores, músculos y vísceras con el SNC.",
                    "La neurona transmite impulsos; la glía sostiene, nutre y protege.",
                ]),
                ("Sinapsis", "", [
                    "La transmisión sináptica usa neurotransmisores y receptores específicos.",
                    "Alteraciones de neurotransmisión pueden generar trastornos motores, cognitivos o sensitivos.",
                ]),
            ]),
            sec("7.2", "Trastornos neurológicos", [
                ("Patrones de lesión", "table", [
                    ["Alteración", "Mecanismo", "Ejemplos"],
                    ["Vascular", "Interrupción del flujo sanguíneo", "Ictus isquémico o hemorrágico"],
                    ["Degenerativa", "Pérdida progresiva neuronal", "Alzheimer, Parkinson"],
                    ["Desmielinizante", "Daño de mielina", "Esclerosis múltiple"],
                    ["Convulsiva", "Descargas neuronales anómalas", "Epilepsia"],
                ]),
            ]),
            sec("7.3", "Órganos de los sentidos", [
                ("Sistemas sensoriales", "grid2", [
                    ["Visión", "Retina, nervio óptico y vías visuales."],
                    ["Audición", "Oído externo, medio, interno y vía auditiva."],
                    ["Equilibrio", "Sistema vestibular y cerebelo."],
                    ["Sensibilidad", "Receptores cutáneos, dolor, temperatura y propiocepción."],
                ]),
            ]),
        ],
        "key": [
            "La neurona comunica señales; la glía mantiene soporte y protección.",
            "Ictus, epilepsia, Parkinson y Alzheimer expresan mecanismos fisiopatológicos diferentes.",
            "Los sentidos convierten estímulos físicos o químicos en señales nerviosas.",
        ],
    },
    {
        "code": "U8",
        "emoji": "🍽️",
        "title": "Fisiopatología del aparato digestivo",
        "desc": "Digestión, absorción, motilidad, hígado, páncreas y enfermedades digestivas frecuentes.",
        "sections": [
            sec("8.1", "Función digestiva", [
                ("Etapas", "flow", [
                    "Ingesta y masticación.",
                    "Digestión mecánica y química.",
                    "Absorción de nutrientes.",
                    "Motilidad y tránsito intestinal.",
                    "Eliminación de residuos.",
                ]),
                ("Órganos principales", "", [
                    "Tubo digestivo: boca, esófago, estómago, intestino delgado, colon y recto.",
                    "Órganos anexos: hígado, vesícula biliar y páncreas.",
                ]),
            ]),
            sec("8.2", "Alteraciones digestivas", [
                ("Mecanismos", "table", [
                    ["Mecanismo", "Descripción", "Ejemplos"],
                    ["Inflamatorio", "Daño de mucosa o pared", "Gastritis, colitis"],
                    ["Obstructivo", "Bloqueo del tránsito", "Íleo, tumores"],
                    ["Malabsortivo", "Fallo de absorción", "Celiaquía, insuficiencia pancreática"],
                    ["Hepatobiliar", "Alteración de bilis o hepatocitos", "Hepatitis, colelitiasis"],
                ]),
            ]),
            sec("8.3", "Patologías frecuentes", [
                ("Ejemplos clave", "grid2", [
                    ["Reflujo gastroesofágico", "Paso de contenido ácido al esófago."],
                    ["Úlcera péptica", "Lesión de mucosa gástrica o duodenal."],
                    ["Hepatitis", "Inflamación hepática infecciosa, tóxica o autoinmune."],
                    ["Pancreatitis", "Inflamación pancreática con activación enzimática."],
                ]),
            ]),
        ],
        "key": [
            "Digestión y absorción dependen de motilidad, secreciones y superficie intestinal.",
            "Malabsorción causa déficit nutricional aunque la ingesta sea adecuada.",
            "Hígado y páncreas son órganos clave para metabolismo y digestión.",
        ],
    },
    {
        "code": "U9",
        "emoji": "💧",
        "title": "Fisiopatología del sistema urinario",
        "desc": "Nefrona, filtración, equilibrio hidroelectrolítico, insuficiencia renal e infecciones urinarias.",
        "sections": [
            sec("9.1", "Función renal", [
                ("Nefrona", "", [
                    "La nefrona es la unidad funcional del riñón.",
                    "Filtración glomerular, reabsorción tubular y secreción tubular forman la orina.",
                    "El riñón regula agua, electrolitos, pH, presión arterial y eliminación de desechos.",
                ]),
                ("Hormonas renales", "grid2", [
                    ["Renina", "Participa en regulación de presión arterial."],
                    ["Eritropoyetina", "Estimula producción de eritrocitos."],
                    ["Calcitriol", "Forma activa de vitamina D."],
                    ["ADH/Aldosterona", "Regulan agua y sodio sobre túbulos renales."],
                ]),
            ]),
            sec("9.2", "Alteraciones urinarias", [
                ("Patologías", "table", [
                    ["Trastorno", "Mecanismo", "Manifestaciones"],
                    ["Insuficiencia renal aguda", "Deterioro rápido de función renal", "Oliguria, retención de productos nitrogenados"],
                    ["Enfermedad renal crónica", "Pérdida progresiva e irreversible", "Anemia, hipertensión, alteraciones óseas"],
                    ["Glomerulonefritis", "Inflamación glomerular", "Hematuria, proteinuria"],
                    ["Infección urinaria", "Colonización bacteriana", "Disuria, polaquiuria, fiebre si asciende"],
                ]),
            ]),
            sec("9.3", "Desequilibrios", [
                ("Consecuencias", "", [
                    "El fallo renal altera volumen, electrolitos, equilibrio ácido-base y eliminación de toxinas.",
                    "La proteinuria, hematuria y cambios en diuresis orientan hacia daño renal o urinario.",
                ]),
            ]),
        ],
        "key": [
            "La nefrona filtra, reabsorbe y secreta para formar orina.",
            "El riñón regula presión arterial, pH, agua, electrolitos y eritropoyesis.",
            "Insuficiencia renal aguda es rápida; crónica es progresiva e irreversible.",
        ],
    },
    {
        "code": "U10",
        "emoji": "❤️",
        "title": "Sistema cardiocirculatorio",
        "desc": "Anatomofisiología cardiovascular, presión arterial, insuficiencia cardiaca, arritmias y enfermedad vascular.",
        "sections": [
            sec("10.1", "Función cardiovascular", [
                ("Componentes", "", [
                    "El corazón impulsa sangre mediante ciclos de sístole y diástole.",
                    "Arterias distribuyen sangre a presión; venas devuelven sangre al corazón.",
                    "Capilares permiten intercambio de gases, nutrientes y desechos.",
                ]),
                ("Determinantes", "grid2", [
                    ["Gasto cardíaco", "Frecuencia cardíaca x volumen sistólico."],
                    ["Presión arterial", "Depende de gasto cardíaco y resistencia periférica."],
                    ["Retorno venoso", "Condiciona llenado cardíaco."],
                    ["Perfusión tisular", "Aporte sanguíneo adecuado a tejidos."],
                ]),
            ]),
            sec("10.2", "Patología cardiaca", [
                ("Trastornos", "table", [
                    ["Trastorno", "Mecanismo", "Consecuencia"],
                    ["Insuficiencia cardiaca", "El corazón no bombea suficiente sangre", "Congestión, disnea, edema"],
                    ["Cardiopatía isquémica", "Déficit de flujo coronario", "Angina, infarto"],
                    ["Arritmia", "Alteración del ritmo", "Palpitaciones, síncope, bajo gasto"],
                    ["Valvulopatía", "Estenosis o insuficiencia valvular", "Sobrecarga de cavidades"],
                ]),
            ]),
            sec("10.3", "Patología vascular", [
                ("Vasos sanguíneos", "", [
                    "La aterosclerosis estrecha arterias por placas lipídicas e inflamatorias.",
                    "La hipertensión mantenida daña vasos, corazón, riñón y cerebro.",
                    "Trombosis y embolia pueden interrumpir el flujo y producir isquemia.",
                ]),
            ]),
        ],
        "key": [
            "Gasto cardíaco = frecuencia cardíaca x volumen sistólico.",
            "Insuficiencia cardiaca produce bajo gasto y/o congestión.",
            "Aterosclerosis, hipertensión y trombosis son ejes de enfermedad vascular.",
        ],
    },
    {
        "code": "U11",
        "emoji": "⚖️",
        "title": "Trastornos endocrino-metabólicos",
        "desc": "Hormonas, glucosa, lípidos, diabetes, tiroides y alteraciones metabólicas.",
        "sections": [
            sec("11.1", "Sistema endocrino", [
                ("Principios", "", [
                    "Las hormonas son mensajeros químicos que regulan metabolismo, crecimiento, reproducción y equilibrio interno.",
                    "Actúan sobre órganos diana con receptores específicos.",
                    "La regulación suele operar por retroalimentación negativa.",
                ]),
                ("Ejes hormonales", "grid2", [
                    ["Hipotálamo-hipófisis", "Control central de múltiples glándulas."],
                    ["Tiroides", "Regula metabolismo basal."],
                    ["Páncreas endocrino", "Regula glucemia con insulina y glucagón."],
                    ["Suprarrenales", "Cortisol, aldosterona y catecolaminas."],
                ]),
            ]),
            sec("11.2", "Metabolismo de la glucosa", [
                ("Diabetes mellitus", "", [
                    "La diabetes se caracteriza por hiperglucemia crónica.",
                    "Tipo 1: déficit absoluto de insulina por destrucción beta pancreática.",
                    "Tipo 2: resistencia a insulina y fallo progresivo de secreción.",
                    "Complicaciones: vasculares, renales, neurológicas, oculares y cardiovasculares.",
                ]),
                ("Control glucémico", "table", [
                    ["Hormona", "Efecto", "Situación"],
                    ["Insulina", "Disminuye glucemia", "Después de ingesta"],
                    ["Glucagón", "Aumenta glucemia", "Ayuno"],
                    ["Cortisol/adrenalina", "Aumentan disponibilidad energética", "Estrés"],
                ]),
            ]),
            sec("11.3", "Tiroides y lípidos", [
                ("Alteraciones", "grid2", [
                    ["Hipotiroidismo", "Metabolismo lento, cansancio, aumento de peso, intolerancia al frío."],
                    ["Hipertiroidismo", "Metabolismo aumentado, pérdida de peso, taquicardia, nerviosismo."],
                    ["Dislipemia", "Alteración de colesterol o triglicéridos con riesgo cardiovascular."],
                    ["Síndrome metabólico", "Obesidad central, resistencia a insulina, HTA y dislipemia."],
                ]),
            ]),
        ],
        "key": [
            "Las hormonas regulan funciones a distancia mediante receptores específicos.",
            "Diabetes tipo 1 = déficit de insulina; tipo 2 = resistencia a insulina.",
            "Dislipemia y síndrome metabólico elevan riesgo cardiovascular.",
        ],
    },
]

QUIZ_QUESTIONS = [
    ("¿Cómo denominamos a las sustancias segregadas a la sangre por glándulas endocrinas y que afectan al comportamiento de otras células del cuerpo humano?", "Hormonas"),
    ("¿Cuál de las siguientes hormonas produce un descenso de la glucemia?", "Insulina"),
    ("¿Cuál de los siguientes órganos no está implicado en el sistema inmunitario?", "Todos están implicados"),
    ("¿Cuántos huesos forman parte de la columna vertebral?", "33"),
    ("¿Qué cámaras (o cavidades) reciben la sangre desde el exterior del corazón?", "Aurículas"),
    ("¿Qué nombre recibe el cuadro clínico caracterizado por atrofia muscular, pérdida progresiva de grasa, astenia, anorexia y anemia acompañado de una elevada pérdida de peso?", "Caquexia"),
    ("¿Qué órgano musculoso bombea la sangre produciendo la principal fuerza implicada en su movimiento a través del cuerpo?", "Corazón"),
    ("¿Qué secreción es producida por el hígado?", "Bilis"),
    ("¿Qué trastorno alimenticio se caracteriza por la ingesta exagerada de agua con el objetivo de saciarse y evitar así la sensación de hambre por ayuno?", "Potomanía"),
    ("¿Qué volumen pulmonar es el que se puede inspirar a partir del volumen corriente mediante una inspiración forzada?", "Volumen de reserva inspiratorio"),
    ("Adquisición de material genético por la acción de virus.", "Transducción"),
    ("Aplicación de radiaciones ionizantes para causar la muerte de las células tumorales.", "Radioterapia"),
    ("Aumento de la cantidad de células de un tejido, produciéndose también un aumento del tamaño del órgano.", "Hiperplasia"),
    ("Bacterias que soportan temperaturas que rondan los 50-80 ºC, pudiendo incluso multiplicarse a dichas temperaturas.", "Bacterias termófilas"),
    ("Bolo alimenticio parcialmente digerido tras su paso por el estómago.", "Quimo"),
    ("Cordón nervioso que parte de la base del encéfalo y se extiende por la espalda protegida por la columna vertebral.", "Médula espinal"),
    ("Cuando una enfermedad dura tres meses o más, se dice que es de tipo.", "Crónico"),
    ("El proceso por el que el aire es expulsado de los pulmones al aumentar la presión en su interior por el movimiento de los músculos recibe el nombre de.", "Espiración"),
    ("El SIDA está causado por.", "El virus del VIH"),
    ("Inflamación de las meninges por la invasión de microorganismos.", "Meningitis infecciosa"),
    ("Inmunidad adquirida cuando sistema inmunitario entra en contacto con un antígeno y desarrolla anticuerpos de por sí mismo para combatir la enfermedad.", "Inmunidad activa"),
    ("La muerte celular programada de las células se denomina.", "Apoptosis"),
    ("La sed excesiva, producida en la mayoría de los casos por la eliminación excesiva de líquidos corporales, se conoce como.", "Polidipsia"),
    ("La unidad básica de filtración de los riñones es.", "La nefrona"),
    ("Las bacterias mesófilas tienen una temperatura óptima de.", "25-45 ºC"),
    ("Las moléculas que forman parte de los seres vivos se denominan.", "Biomoléculas"),
    ("Los gliomas se forman partir de.", "Células de la glía"),
    ("Mecanismo de muerte programada de la célula, que permite que la célula sea eliminada cuando ha habido en una lesión en procesos clave de su fisiología.", "Apoptosis"),
    ("Movimiento que induce al aire a entrar en los pulmones atravesando las vías respiratorias superiores hasta llegar a los alveolos.", "Inspiración"),
    ("Neoplasias en las que se forman tumores localizados, bien empaquetados y que no tienen capacidad de invadir otros tejidos.", "Neoplasia benigna"),
    ("Neutrófilos, eosinófilos y basófilos son.", "Todas las anteriores son ciertas"),
    ("Parte del sistema inmunitario que constituye la primera línea de defensa ante las amenazas.", "Inmunidad natural"),
    ("Plano imaginario que divide el cuerpo de arriba abajo y de un lado a otro, dividiéndolo en una parte ventral y otra dorsal.", "A y B son correctas"),
    ("Presencia de proteínas en la orina, en cantidades superiores a las normales.", "Proteinuria"),
    ("Principal órgano implicado en la fonación, formado por una serie de cartílagos que permiten la apertura o cierre del paso a las vías respiratorias inferiores.", "Laringe"),
    ("Receptores sensoriales especializados en causar impulsos nerviosos cuando se unen a sustancias químicas.", "Quimiorreceptores"),
    ("Sustancias que inhiben una o varias etapas del ciclo de multiplicación viral dentro de las células huésped.", "Antiviral"),
    ("Tipo de tejido que encontramos recubriendo las superficies del cuerpo, tanto las internas como las externas.", "Tejido epitelial"),
    ("Última porción del tubo digestivo en la que se reabsorbe una gran parte del agua y electrolitos, y el material no digerido se compacta para formar las heces.", "Intestino grueso"),
    ("Unidad básica de filtración de los riñones, que está formada por los glomérulos, la cápsula de Bowman y un túbulo contorneado.", "Nefrona"),
]


def render_block(title: str, kind: str, data: list[str] | list[list[str]]) -> str:
    icon = {"table": "📊", "grid2": "📋", "flow": "📌"}.get(kind, "")
    cls = " purple" if kind else ""
    out = [f'<div class="stitle{cls}">{icon} {esc(title)}</div>', '<div class="cbody">']
    if kind == "table":
        out.append('<div class="tbl"><table>')
        for i, row in enumerate(data):
            out.append("<tr>")
            for cell in row:
                tag = "th" if i == 0 else "td"
                out.append(f"<{tag}>{esc(cell)}</{tag}>")
            out.append("</tr>")
        out.append("</table></div>")
    elif kind == "grid2":
        out.append('<div class="grid2">')
        for label, value in data:
            out.append(f'<div class="gitem"><div class="gl">{esc(label)}</div><div class="gv">{esc(value)}</div></div>')
        out.append("</div>")
    elif kind == "flow":
        out.append('<div class="dia">')
        for step in data:
            out.append(f'<div class="dstep"><span class="arr">→</span>{esc(step)}</div>')
        out.append("</div>")
    else:
        out.append("<ul>")
        for li in data:
            out.append(f"<li>{esc(li)}</li>")
        out.append("</ul>")
    out.append("</div>")
    return "\n".join(out)


def docs_section(unit_code: str) -> str:
    docs = DOCS_BY_UNIT.get(unit_code, [])
    if not docs:
        return ""
    rows = [["Documento", "Tamaño", "Abrir"]]
    for doc in sorted(docs, key=lambda d: d["title"]):
        rows.append([doc["title"], f'{doc["size_mb"]} MB', f'<a href="{esc(doc["path"])}" target="_blank" rel="noopener">PDF</a>'])
    html_rows = ['<div class="secc docs"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">📎</span>Documentos fuente</div><div class="secb"><div class="stitle purple">📚 PDFs usados</div><div class="cbody"><div class="tbl"><table>']
    for i, row in enumerate(rows):
        html_rows.append("<tr>")
        for cell in row:
            tag = "th" if i == 0 else "td"
            html_rows.append(f"<{tag}>{cell if str(cell).startswith('<a ') else esc(cell)}</{tag}>")
        html_rows.append("</tr>")
    html_rows.append("</table></div></div></div></div>")
    return "\n".join(html_rows)


def extract_intro(pdf_key: str) -> str:
    """Extract introduction text from a PDF text file."""
    if not pdf_key:
        return ""
    txt_path = TEXTS_DIR / f"{pdf_key}.txt"
    if not txt_path.exists():
        return ""
    text = txt_path.read_text("utf-8", errors="replace")
    # Find introduction section
    m = re.search(r"(?:Introducci[óo]n|Introducción)(.*?)(?=\n\s*(?:\d+\.\d+|\d+\.|Al finalizar|$))", text, re.DOTALL)
    if m:
        intro = m.group(1).strip()
        intro = re.sub(r"[^\S\n]{3,}", " ", intro)
        intro = re.sub(r"\n{2,}", "\n\n", intro)
        return " ".join(intro.split()[:150])
    return ""


def extract_sections_text(pdf_key: str) -> list[tuple[str, str]]:
    """Extract numbered sections with their content from a PDF."""
    if not pdf_key:
        return []
    txt_path = TEXTS_DIR / f"{pdf_key}.txt"
    if not txt_path.exists():
        return []
    text = txt_path.read_text("utf-8", errors="replace")
    sections = []
    pattern = r"(\d+\.\d+(?:\.\d+)?)\.?\s*\n\s*([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÑáéíóúñ\s,;:()]+?)(?=\n)"
    matches = list(re.finditer(pattern, text))
    for i, m in enumerate(matches):
        num = m.group(1)
        title = m.group(2).strip()
        start = m.end()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        content = text[start:end].strip()
        content = re.sub(r"[^\S\n]{3,}", " ", content)
        content = re.sub(r"\n{2,}", "\n\n", content)
        if len(content) > 1500:
            content = content[:1500] + "..."
        if len(title) > 5 and len(title) < 100 and len(content) > 50:
            sections.append((num, title, content))
    return sections[:12]


def build() -> str:
    total = len(UNITS) + 2
    quiz_index = len(UNITS)
    last = total - 1
    
    # Map unit codes to their main PDF file for text extraction
    PDF_KEYS = {
        "U1": "U1_Reconocimiento_de_la_estructura_y_organización_general_de",
        "U2": "U2_Identificación_del_proceso_de_desarrollo_de_la_enfermedad",
        "U3": "U3_Reconocimiento_de_los_trastornos_del_sistema_inmunitario",
        "U4": "U4_La_infección._Principales_enfermedades_infecciosas",
        "U5": "U5_Identificación_del_proceso_de_desarrollo_tumoral",
        "U6": "U6_Fisiopatología_del_aparato_respiratorio",
        "U7": "U7_Fisiopatología_del_sistema_nervioso_y_los_órg",
        "U8": "U8_Fisiopatología_del_aparato_digestivo",
        "U9": "U9_Fisiopatología_del_sistema_urinario",
        "U10": "U10_Anatomofisiología_cardiocirculatoria_Reconocimiento_de_t",
        "U11": "",  # No main PDF for U11
    }
    
    nav = []
    for i, unit in enumerate(UNITS):
        title = unit["title"][:34] + ("…" if len(unit["title"]) > 34 else "")
        nav.append(f'<button class="nav-btn{" active" if i == 0 else ""}" onclick="x({i})"><b>{unit["code"]}</b> {esc(title)}</button>')
    nav.append(f'<button class="nav-btn" onclick="x({quiz_index})"><b>📝</b> Cuestionario</button>')
    nav.append(f'<button class="nav-btn" onclick="x({last})"><b>📚</b> Directos</button>')

    body = []
    for i, unit in enumerate(UNITS):
        active = " active" if i == 0 else ""
        sections = unit["sections"]
        topic_count = sum(len(s["content"]) for s in sections)
        body.append(f'<div class="unit{active}" id="u{i}">')
        body.append(f'''<div class="hero"><h2>{unit["emoji"]} <span class="c">{unit["code"]}:</span> {esc(unit["title"])}</h2><p>{esc(unit["desc"])}</p>
<div class="badges"><span class="badge b1">📖 {len(sections)} secciones</span><span class="badge b2">📄 {topic_count} temas</span><span class="badge b3">🧬 {unit["code"]}</span></div></div>''')
        for section in sections:
            body.append(f'<div class="secc"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">{esc(section["num"])}</span>{esc(section["title"])}</div><div class="secb">')
            for title, kind, data in section["content"]:
                body.append(render_block(title, kind, data))
            body.append("</div></div>")
        body.append(docs_section(unit["code"]))
        body.append(f'''<div class="secc" style="border-left:3px solid var(--y)"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">⭐</span>Puntos Clave</div><div class="secb"><div class="stitle orange">Lo más importante de {unit["code"]}</div><div class="cbody"><ul>''')
        for kp in unit["key"]:
            body.append(f'<li style="font-size:12px;color:var(--y);font-weight:500">{esc(kp)}</li>')
        body.append("</ul></div></div></div>")
        
        # Add extra content from PDF introduction
        pdf_key = PDF_KEYS.get(unit["code"], "")
        intro = extract_intro(pdf_key)
        if intro:
            body.append(f'<div class="secc" style="border-left:3px solid var(--b)"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">📖</span>Ampliación de contenido</div><div class="secb"><div class="stitle purple">📖 Introducción de la unidad</div><div class="cbody"><p>{esc(intro)}</p></div></div></div>')
        
        # Add extra sections from PDF
        extra_sections = extract_sections_text(pdf_key)
        if extra_sections:
            for snum, stitle, scontent in extra_sections[:6]:
                cp = scontent.replace("\n\n", "</p><p>").replace("\n", " ")
                body.append(f'<div class="secc" style="border-left:3px solid var(--b)"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">{esc(snum)}</span>{esc(stitle[:70])}</div><div class="secb"><div class="cbody"><p>{esc(cp[:1800])}</p></div></div></div>')
        
        body.append('<div class="pwrap"><div class="pbar">')
        for p in range(total):
            body.append(f'<div class="pdot {"a" if p <= i else ""}"></div>')
        body.append(f'</div><span style="font-size:10px;color:var(--t2)">{unit["code"]}/{total}</span><div class="nava"><button class="navb" onclick="xma({i-1},{last})">‹</button><button class="navb" onclick="xmi({i+1},{last})">›</button></div></div></div>')

    body.append(f'<div class="unit" id="u{quiz_index}">')
    body.append('''<div class="hero"><h2>📝 <span class="c">Cuestionario:</span> Fisiopatología</h2><p>Preguntas de práctica con solo la respuesta correcta.</p>
<div class="badges"><span class="badge b1">✅ 40 preguntas</span><span class="badge b2">📌 Respuesta directa</span><span class="badge b3">📝 Repaso</span></div></div>''')
    for start in range(0, len(QUIZ_QUESTIONS), 10):
        end = min(start + 10, len(QUIZ_QUESTIONS))
        body.append(f'<div class="secc"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">Q.{start // 10 + 1}</span>Preguntas {start + 1}-{end}</div><div class="secb"><div class="stitle purple">📊 Pregunta y respuesta correcta</div><div class="cbody"><div class="tbl"><table>')
        body.append("<tr><th>#</th><th>Pregunta</th><th>Respuesta correcta</th></tr>")
        for offset, (question, answer) in enumerate(QUIZ_QUESTIONS[start:end], start=start + 1):
            body.append(f"<tr><td>{offset}</td><td>{esc(question)}</td><td>{esc(answer)}</td></tr>")
        body.append("</table></div></div></div></div>")
    body.append('<div class="pwrap"><div class="pbar">')
    for p in range(total):
        body.append(f'<div class="pdot {"a" if p <= quiz_index else ""}"></div>')
    body.append(f'</div><span style="font-size:10px;color:var(--t2)">Cuestionario/{total}</span><div class="nava"><button class="navb" onclick="xma({quiz_index-1},{last})">‹</button><button class="navb" onclick="xmi({quiz_index+1},{last})">›</button></div></div></div>')

    body.append(f'<div class="unit" id="u{last}">')
    body.append('''<div class="hero"><h2>📚 <span class="c">Directos:</span> clases y repasos</h2><p>Diapositivas generales recibidas como apoyo transversal de la asignatura.</p>
<div class="badges"><span class="badge b1">🎞️ 5 directos</span><span class="badge b2">📎 PDF fuente</span><span class="badge b3">📚 Repaso</span></div></div>''')
    rows = [["Documento", "Tamaño", "Abrir"]]
    for doc in sorted(DIRECTOS, key=lambda d: d["title"]):
        rows.append([doc["title"], f'{doc["size_mb"]} MB', f'<a href="{esc(doc["path"])}" target="_blank" rel="noopener">PDF</a>'])
    body.append('<div class="secc"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span><span class="num">📚</span>Documentos de directos</div><div class="secb"><div class="stitle purple">📎 PDFs</div><div class="cbody"><div class="tbl"><table>')
    for i, row in enumerate(rows):
        body.append("<tr>")
        for cell in row:
            tag = "th" if i == 0 else "td"
            body.append(f"<{tag}>{cell if str(cell).startswith('<a ') else esc(cell)}</{tag}>")
        body.append("</tr>")
    body.append("</table></div></div></div></div>")
    body.append('<div class="pwrap"><div class="pbar">')
    for _ in range(total):
        body.append('<div class="pdot a"></div>')
    body.append(f'</div><span style="font-size:10px;color:var(--t2)">Directos/{total}</span><div class="nava"><button class="navb" onclick="xma({last-1},{last})">‹</button><button class="navb" onclick="xmi({last+1},{last})">›</button></div></div></div>')

    css = """:root{--bg:#0a0f1f;--card:#111827;--card2:#1a2332;--a:#00d4aa;--a2:#7c5bf0;--t:#e8ecf5;--t2:#8892b0;--b:#4a9eff;--y:#f5c842;--o:#ff9f43}
*{margin:0;padding:0;box-sizing:border-box;scroll-behavior:smooth}body{font-family:'Segoe UI',system-ui,sans-serif;background:var(--bg);color:var(--t);min-height:100vh}::selection{background:rgba(0,212,170,.25)}
.topbar{background:linear-gradient(135deg,#0a1025,#14203a);padding:12px 20px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid rgba(255,255,255,.06);position:sticky;top:0;z-index:100;flex-wrap:wrap;gap:8px}.topbar h1{font-size:17px;font-weight:800;background:linear-gradient(135deg,var(--a),#48dbfb);-webkit-background-clip:text;-webkit-text-fill-color:transparent}.topbar .sub{font-size:10px;color:var(--t2);-webkit-text-fill-color:var(--t2)}
.searchbox{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.08);border-radius:8px;padding:8px 12px;color:var(--t);width:200px;font-size:12px;outline:none;transition:.3s}.searchbox:focus{border-color:var(--a);background:rgba(0,212,170,.05);width:240px}.searchbox::placeholder{color:var(--t2);opacity:.6}
.nav{display:flex;gap:5px;padding:10px 20px;background:rgba(10,14,26,.95);border-bottom:1px solid rgba(255,255,255,.04);position:sticky;top:47px;z-index:99;overflow-x:auto}.nav-btn{padding:6px 14px;border-radius:8px;border:none;cursor:pointer;font-weight:600;font-size:11px;transition:.2s;background:var(--card);color:var(--t2);white-space:nowrap;flex-shrink:0}.nav-btn:hover{background:var(--card2);transform:translateY(-1px)}.nav-btn.active{background:linear-gradient(135deg,var(--a),#00b894);color:#0a0e1a;box-shadow:0 2px 12px rgba(0,212,170,.2)}
.main{max-width:1000px;margin:0 auto;padding:14px 18px 50px}.unit{display:none;animation:fadeIn .3s}.unit.active{display:block}@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}.hero{background:linear-gradient(135deg,var(--card),#0e1729);border-radius:12px;padding:20px 24px;margin-bottom:14px;border:1px solid rgba(255,255,255,.05)}.hero h2{font-size:18px;font-weight:700;margin-bottom:5px}.hero h2 .c{color:var(--a)}.hero p{color:var(--t2);font-size:12px}.badges{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}.badge{padding:3px 9px;border-radius:5px;font-size:10px;font-weight:500}.b1{background:rgba(0,212,170,.12);color:var(--a)}.b2{background:rgba(74,158,255,.12);color:var(--b)}.b3{background:rgba(124,91,240,.12);color:var(--a2)}
.secc{background:var(--card);border-radius:12px;margin-bottom:10px;border:1px solid rgba(255,255,255,.04);overflow:hidden}.sech{display:flex;align-items:center;gap:8px;padding:12px 16px;cursor:pointer;user-select:none;transition:.15s;font-size:13px;font-weight:600}.sech:hover{background:rgba(255,255,255,.02)}.sech .arrow{font-size:10px;transition:.2s;width:16px;text-align:center;color:var(--a);flex-shrink:0}.sech .arrow.o{transform:rotate(90deg)}.sech .num{color:var(--a);font-weight:700;min-width:30px;font-size:12px}.secb{display:none;padding:0 16px 14px;border-top:1px solid rgba(255,255,255,.04);padding-top:10px}.secb.open{display:block}
.stitle{padding:6px 10px;font-size:12px;font-weight:600;color:var(--t);background:var(--card2);border-radius:6px;margin:8px 0 6px;display:flex;align-items:center;gap:6px;border-left:3px solid var(--a)}.stitle.purple{border-left-color:var(--a2)}.stitle.orange{border-left-color:var(--o)}.cbody{padding:2px 6px}.cbody p{font-size:12px;line-height:1.65;color:var(--t2);margin-bottom:6px}.cbody ul{list-style:none;padding:0 4px}.cbody ul li{font-size:12px;color:var(--t2);padding:3px 0 3px 18px;position:relative;line-height:1.5}.cbody ul li::before{content:"▸";position:absolute;left:2px;color:var(--a);font-weight:700}
.tbl{overflow-x:auto;margin:6px 0;border-radius:6px;font-size:11px}.tbl table{width:100%;border-collapse:collapse}.tbl th{background:var(--card2);color:var(--a);padding:6px 10px;text-align:left;font-weight:600;border-bottom:1px solid rgba(0,212,170,.15);white-space:nowrap;font-size:11px}.tbl td{padding:5px 10px;border-bottom:1px solid rgba(255,255,255,.04);color:var(--t2);vertical-align:top}.tbl tr:hover td{background:rgba(0,212,170,.03)}a{color:var(--a);text-decoration:none}a:hover{text-decoration:underline}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:6px 0}.gitem{padding:8px 10px;background:var(--card2);border-radius:6px;border:1px solid rgba(255,255,255,.04)}.gitem .gl{color:var(--a);font-size:11px;font-weight:600;margin-bottom:2px}.gitem .gv{color:var(--t2);font-size:11px;line-height:1.4}.dia{display:flex;flex-direction:column;gap:4px;padding:8px 0}.dstep{display:flex;align-items:flex-start;gap:8px;padding:6px 10px;background:var(--card2);border-radius:6px;font-size:11px;color:var(--t2);line-height:1.45}.dstep .arr{color:var(--a);font-weight:700;min-width:20px}
.pwrap{display:flex;align-items:center;gap:10px;padding:10px 16px;background:var(--card);border-radius:12px;border:1px solid rgba(255,255,255,.04);margin:14px 0 6px}.pbar{flex:1;display:flex;gap:3px}.pdot{height:4px;border-radius:2px;flex:1;background:var(--card2);transition:.3s}.pdot.a{background:linear-gradient(90deg,var(--a),var(--b))}.nava{display:flex;gap:5px}.navb{width:28px;height:28px;border-radius:6px;border:1px solid rgba(255,255,255,.08);background:var(--card2);color:var(--t2);cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:13px;transition:.15s}.navb:hover{background:var(--a);color:#0a0e1a;border-color:var(--a)}.st{position:fixed;bottom:20px;right:20px;width:36px;height:36px;border-radius:50%;background:var(--a);color:#0a0e1a;border:none;cursor:pointer;font-size:18px;opacity:0;transition:.3s;pointer-events:none;z-index:50;box-shadow:0 3px 12px rgba(0,212,170,.3)}.st.v{opacity:1;pointer-events:auto}
@media(max-width:768px){.topbar{padding:10px 14px}.searchbox{width:100%}.searchbox:focus{width:100%}.nav{top:42px;padding:8px 12px}.main{padding:10px 12px}.hero{padding:14px 16px}.hero h2{font-size:15px}.sech{padding:10px 12px;font-size:12px}.grid2{grid-template-columns:1fr}}"""

    script = f"""let cu=0;
function x(i){{let u=document.getElementById('u'+i);let b=document.querySelectorAll('.nav-btn');document.querySelectorAll('.unit').forEach(e=>e.classList.remove('active'));b.forEach(e=>e.classList.remove('active'));if(u)u.classList.add('active');if(b[i])b[i].classList.add('active');cu=i;window.scrollTo({{top:0,behavior:'smooth'}});}}
function xma(i,m){{if(i>=0)x(i)}}function xmi(i,m){{if(i<=m)x(i)}}
function su(q){{q=q.toLowerCase().trim();if(!q){{x(cu);return;}}document.querySelectorAll('.unit').forEach((u,i)=>{{let m=u.textContent.toLowerCase().includes(q);u.classList.toggle('active',m);let b=document.querySelectorAll('.nav-btn');if(b[i])b[i].classList.toggle('active',m);}});}}
function tsec(el){{let b=el.nextElementSibling;if(!b)return;b.classList.toggle('open');el.querySelector('.arrow').classList.toggle('o',b.classList.contains('open'));}}
window.addEventListener('scroll',()=>{{document.getElementById('st').classList.toggle('v',window.scrollY>300)}});
document.addEventListener('keydown',e=>{{if(e.target.tagName==='INPUT')return;if(e.key==='ArrowRight'||e.key==='ArrowDown'){{e.preventDefault();x(Math.min(cu+1,{last}));}}if(e.key==='ArrowLeft'||e.key==='ArrowUp'){{e.preventDefault();x(Math.max(cu-1,0));}}}});
let tx=0;document.addEventListener('touchstart',e=>{{tx=e.changedTouches[0].screenX}});document.addEventListener('touchend',e=>{{if(e.target.tagName==='INPUT')return;let d=e.changedTouches[0].screenX-tx;if(Math.abs(d)>80)x(Math.max(0,Math.min({last},cu-(d>0?1:-1))));}});"""

    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>Fisiopatología — Guía Interactiva</title><style>{css}</style></head>
<body><div class="topbar"><div><h1>🧬 Fisiopatología</h1><div class="sub">Guía interactiva de estudio • 11 unidades</div></div><input class="searchbox" id="s" placeholder="🔍 Buscar..." oninput="su(this.value)"></div>
<div class="nav" id="nav">{''.join(nav)}</div><div class="main" id="m">{''.join(body)}</div><button class="st" id="st" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">↑</button><script>{script}</script></body></html>"""


if __name__ == "__main__":
    html_text = build()
    OUT.write_text(html_text, encoding="utf-8")
    total_docs = sum(len(v) for v in DOCS_BY_UNIT.values()) + len(DIRECTOS)
    print(f"HTML generado: {len(html_text):,} chars | {len(UNITS)} unidades | {total_docs} PDFs")
    print(OUT)
