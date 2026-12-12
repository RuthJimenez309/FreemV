# -*- coding: utf-8 -*-
"""Escribe guion/guion.json con el foro de los cuatro tipos de contenidos.

El texto base es el guion del foro (FUNDAUPN) adaptado a los roles:
Victoria modera, Ruth es la docente invitada de ciberseguridad y Alfredo,
Enma, Yesy y Maria exponen un tipo de contenido cada uno.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

GUION = {
    "titulo": "Los tipos de contenidos de aprendizaje",
    "subtitulo": "Foro académico · Aplicación en ciberseguridad",
    "idioma": "es",
    "evento": {
        "diplomado": "Diplomado de Docencia Universitaria – FUNDAUPN",
        "modulo": "Planificación Pedagógica y Estrategias Didácticas en Educación Superior",
        "unidad": "Unidad 2: Los tipos de contenidos de aprendizaje",
        "docente": "Dr. Gustavo González",
        "fecha": "13/21/26",
        "duracion": "12 minutos",
    },
    "personajes": {
        "victoria": {
            "nombre": "Victoria Alfaro", "rol": "Moderadora",
            "voz": "es-MX-DaliaNeural", "rate": "-15%", "color": "#f59e0b",
            "iniciales": "VA", "foto": "caricaturas/victoria.png",
        },
        "alfredo": {
            "nombre": "Alfredo Herrera", "rol": "Contenidos conceptuales",
            "voz": "es-MX-JorgeNeural", "rate": "-18%", "color": "#0ea5e9",
            "iniciales": "AH", "foto": "caricaturas/alfredo.png",
        },
        "enma": {
            "nombre": "Enma Escobar", "rol": "Contenidos procedimentales",
            "voz": "es-CO-SalomeNeural", "rate": "-15%", "color": "#10b981",
            "iniciales": "EE", "foto": "caricaturas/enma.png",
        },
        "yesy": {
            "nombre": "Yesy Herrera", "rol": "Contenidos actitudinales",
            "voz": "es-AR-ElenaNeural", "rate": "-15%", "color": "#ec4899",
            "iniciales": "YH", "foto": "caricaturas/yesy.png",
        },
        "maria": {
            "nombre": "María Guzmán", "rol": "Contenidos socioafectivos",
            "voz": "es-CL-CatalinaNeural", "rate": "-15%", "color": "#a855f7",
            "iniciales": "MG", "foto": "caricaturas/maria.png",
        },
        "ruth": {
            "nombre": "Ruth Jiménez", "rol": "Docente invitada · Aplicación en Ciberseguridad",
            "voz": "es-ES-ElviraNeural", "rate": "-12%", "color": "#6366f1",
            "iniciales": "RJ", "foto": "caricaturas/ruth.png",
        },
        "voz": {
            "nombre": "Voz en off", "rol": "Llamada fraudulenta",
            "voz": "es-ES-AlvaroNeural", "rate": "-22%", "color": "#dc2626",
            "iniciales": "VO", "foto": None,
        },
        "todos": {
            "nombre": "Los cuatro expositores", "rol": "Todos a la vez",
            "voz": "es-MX-DaliaNeural", "rate": "-12%", "color": "#f59e0b",
            "iniciales": "4X", "foto": None,
        },
    },
    "escenas": [
        {
            "id": "s1", "titulo": "Apertura: ¿Tiene cinco minutos?",
            "kicker": "El caso que abre el foro", "fondo": "aula",
            "puntos": ["Vishing: llamada fraudulenta", "Urgencia artificial", "Miedo y presión"],
            "nota": "Suena un teléfono. Ruth contesta en altavoz y una voz con tono urgente pide un código.",
            "lineas": [
                {"id": "s1-1", "quien": "voz", "texto":
                    "Le habla el equipo de seguridad de su banco. Están retirando todo su dinero. Díctenos el código que le acabamos de enviar. Tiene cinco minutos."},
                {"id": "s1-2", "quien": "victoria", "texto":
                    "Levante la mano quien, con ese susto, habría dictado el código. No se preocupen, no tomamos nombres."},
                {"id": "s1-3", "quien": "ruth", "texto":
                    "Yo lo confieso: con eso de «todo su dinero» ya estaba buscando el mensaje."},
                {"id": "s1-4", "quien": "victoria", "texto":
                    "Gracias por la honestidad, Ruth. Seguramente alguien sabía que era una estafa y aun así dudó. Entonces, ¿qué tendría que aprender un estudiante para no caer? ¿Solo una definición? Bienvenidos al foro «Los tipos de contenidos de aprendizaje». Soy Victoria Alfaro, moderadora. Hoy cuatro expositores y nuestra docente invitada, Ruth Jiménez, nos van a rescatar de esa llamada. Empezamos por lo primero: saber qué está pasando."},
                {"id": "s1-5", "quien": "ruth", "texto":
                    "Y quiero aclarar por qué traje esta llamada al aula. En ciberseguridad no basta con saber: hay que saber hacer, querer hacerlo bien y aprender a manejar el miedo. Esos son los cuatro tipos de contenidos que vamos a poner en juego."},
            ],
        },
        {
            "id": "s2", "titulo": "Ronda 1 · Saber qué",
            "kicker": "Contenidos conceptuales", "fondo": "abstract",
            "puntos": ["Hechos: se memorizan", "Conceptos: se comprenden", "Principios: sostienen la disciplina"],
            "nota": "Alfredo explica el saber declarativo y sus tres niveles.",
            "lineas": [
                {"id": "s2-1", "quien": "victoria", "texto":
                    "Alfredo, me acaban de llamar. ¿Qué necesito saber?"},
                {"id": "s2-2", "quien": "alfredo", "texto":
                    "Primero, ponerle nombre al enemigo: eso es vishing, una estafa por llamada. Los contenidos conceptuales son el «saber qué», el conocimiento declarativo. Pozo y Coll distinguen tres niveles. Los hechos, que se memorizan, como el número oficial de su banco. Los conceptos, que hay que comprender, como la diferencia entre una amenaza y una vulnerabilidad. Y los principios, las grandes ideas que sostienen una disciplina, como la defensa en profundidad: ninguna barrera es infalible."},
                {"id": "s2-3", "quien": "ruth", "texto":
                    "Tengo una duda. Si me aprendo de memoria la definición de vishing, ¿ya estoy a salvo?"},
                {"id": "s2-4", "quien": "alfredo", "texto":
                    "Ojalá. Repetir no es comprender. Por eso Pozo propone tres fases: activar lo que el estudiante ya sabe, presentar el contenido de lo general a lo particular y consolidarlo con ejemplos. Y para evaluar, no le pido que recite: le presento un caso nuevo y le pregunto si es una estafa y por qué. Si reconoce el engaño aunque cambie de disfraz, comprendió."},
                {"id": "s2-5", "quien": "victoria", "texto":
                    "O sea que ya sé que me están estafando. Pero sigo con el teléfono en la mano. ¿Y ahora qué hago?"},
                {"id": "s2-6", "quien": "ruth", "texto":
                    "Ahí está el límite del contenido conceptual: puedo nombrar la amenaza y, aun así, no saber cómo reaccionar. En ciberseguridad, el concepto me permite reconocer el mecanismo; la decisión de actuar requiere algo más."},
            ],
        },
        {
            "id": "s3", "titulo": "Ronda 2 · Saber hacer",
            "kicker": "Contenidos procedimentales", "fondo": "abstract",
            "puntos": ["Colgar y verificar", "No compartir códigos", "Reportar el intento"],
            "nota": "Enma lleva la teoría al laboratorio y muestra cómo se entrena un procedimiento.",
            "lineas": [
                {"id": "s3-1", "quien": "enma", "texto":
                    "Ahora actúa. Los contenidos procedimentales son el «saber hacer». Lobo (2025) los describe como acciones, técnicas y estrategias organizadas para lograr un objetivo. En este caso: colgar, no compartir el código, llamar al número oficial y reportar el intento."},
                {"id": "s3-2", "quien": "ruth", "texto":
                    "Eso suena fácil. ¿No basta con que el docente lo explique en una diapositiva?"},
                {"id": "s3-3", "quien": "enma", "texto":
                    "¿Aprendió usted a manejar con una diapositiva? A hacer se aprende haciendo: el docente demuestra, el estudiante practica con guía y después lo intenta solo. En ciberseguridad usamos un laboratorio virtual controlado, donde identifica riesgos, explora, analiza, propone medidas y documenta. Se evalúa observando cómo ejecuta, prueba y aplica el procedimiento (Malavé, 2020)."},
                {"id": "s3-4", "quien": "victoria", "texto":
                    "Perfecto: ya sé qué pasa y qué hacer. Pero imaginen que un estudiante aprende tanto que ahora podría hacer esa llamada él mismo. ¿Quién lo detiene?"},
                {"id": "s3-5", "quien": "ruth", "texto":
                    "En la práctica, el procedimiento se entrena hasta que la respuesta correcta sale sin pensar: colgar, verificar el número oficial, no compartir códigos y reportar. Y se evalúa viendo la ejecución, no repitiendo la teoría."},
            ],
        },
        {
            "id": "s4", "titulo": "Ronda 3 · Saber ser",
            "kicker": "Contenidos actitudinales", "fondo": "abstract",
            "puntos": ["Valores: orientan el juicio", "Actitudes: predisposiciones", "Normas: reglas de conducta"],
            "nota": "Yesy distingue valores, actitudes y normas, y propone evaluarlas en la conducta.",
            "lineas": [
                {"id": "s4-1", "quien": "yesy", "texto":
                    "Lo detiene lo que valora. Los contenidos actitudinales abarcan valores, que orientan nuestro juicio; actitudes, que son predisposiciones relativamente estables; y normas, que son reglas de conducta (Zabala, 2000). Aquí hablamos de integridad, respeto a la privacidad y cumplimiento del protocolo."},
                {"id": "s4-2", "quien": "ruth", "texto":
                    "Con todo respeto, ¿los valores no se traen de casa?"},
                {"id": "s4-3", "quien": "yesy", "texto":
                    "Se traen, y también se siguen aprendiendo. Pero no con sermones. Usamos dilemas morales, juego de roles, debates y casos. Por ejemplo: en una práctica usted encuentra datos personales sin proteger. Nadie lo está viendo. ¿Los copia o lo reporta?"},
                {"id": "s4-4", "quien": "ruth", "texto": "Lo reporto."},
                {"id": "s4-5", "quien": "yesy", "texto":
                    "Muy bien dicho. Ahora falta verlo en la conducta. Las actitudes no se observan directamente: se infieren de lo que la persona dice y hace. Por eso usamos listas de cotejo, registro anecdótico, escalas Likert, portafolios y autoevaluación."},
                {"id": "s4-6", "quien": "victoria", "texto":
                    "Entonces sé qué es, sé qué hacer y quiero hacer lo correcto. ¿Por qué me siguen temblando las manos?"},
            ],
        },
        {
            "id": "s5", "titulo": "Ronda 4 · Sentir y convivir",
            "kicker": "Contenidos socioafectivos", "fondo": "abstract",
            "puntos": ["Reconocer emociones", "Regular el miedo", "Pedir ayuda sin vergüenza"],
            "nota": "María trabaja la dimensión emocional: el estafador no atacó la memoria, atacó el miedo.",
            "lineas": [
                {"id": "s5-1", "quien": "maria", "texto":
                    "Porque el estafador no atacó su memoria: atacó su miedo. Los contenidos socioafectivos se relacionan con reconocer y regular las emociones, sentir empatía y convivir. Bisquerra (2009) los trabaja desde la educación emocional. Lo actitudinal pregunta qué considero correcto. Lo socioafectivo pregunta qué estoy sintiendo y cómo lo manejo."},
                {"id": "s5-2", "quien": "maria", "texto":
                    "Hagamos la prueba. Respiren una vez, lentamente. Esa pausa puede ser la diferencia entre dictar el código y colgar."},
                {"id": "s5-3", "quien": "ruth", "texto":
                    "¿Y si alguien ya cayó? Seguro le da pena contarlo."},
                {"id": "s5-4", "quien": "maria", "texto":
                    "Ahí está lo más importante. Si nos burlamos, la persona calla y el daño puede crecer. Trabajamos con simulaciones, círculos de reflexión y análisis de casos, para que pedir ayuda sea seguro. La evaluación es formativa: diario reflexivo, autoevaluación y conversación después del simulacro. No se califica a nadie por sentir miedo."},
                {"id": "s5-5", "quien": "ruth", "texto":
                    "En ciberseguridad lo vemos así: el concepto me ayuda a nombrar la amenaza; el procedimiento me dice qué hacer; la actitud me impide usar lo aprendido para dañar; y lo socioafectivo me permite pedir ayuda sin vergüenza."},
                {"id": "s5-6", "quien": "victoria", "texto":
                    "Entonces los cuatro contenidos no compiten: se necesitan."},
            ],
        },
        {
            "id": "s6", "titulo": "Preguntas del público",
            "kicker": "Una sola actividad, cuatro miradas", "fondo": "aula",
            "puntos": ["¿Cuál dejar fuera?", "Los cuatro se necesitan", "Una rúbrica integral"],
            "nota": "Ruth lanza la primera pregunta oficial. Los cuatro expositores responden a la vez.",
            "lineas": [
                {"id": "s6-1", "quien": "ruth", "texto":
                    "Victoria, si solo tengo una hora de clase, ¿cuál de los cuatro puedo dejar fuera?"},
                {"id": "s6-2", "quien": "victoria", "texto":
                    "Los cuatro expositores responden al mismo tiempo."},
                {"id": "s6-3", "quien": "todos", "texto": "¡El mío no!"},
                {"id": "s6-4", "quien": "alfredo", "texto": "Sin conceptos, no reconoce la estafa."},
                {"id": "s6-5", "quien": "enma", "texto": "Sin procedimiento, la reconoce y no sabe qué hacer."},
                {"id": "s6-6", "quien": "yesy", "texto": "Sin actitudes, puede usar lo aprendido para dañar."},
                {"id": "s6-7", "quien": "maria", "texto": "Y sin manejo emocional, el miedo puede ganarle a todo lo anterior."},
                {"id": "s6-8", "quien": "ruth", "texto":
                    "Entonces no necesito cuatro clases. Necesito una buena actividad, como esta llamada, y una rúbrica que mire las cuatro cosas: qué sabe, qué hace, qué valora y qué siente el estudiante."},
                {"id": "s6-9", "quien": "victoria", "texto":
                    "Ruth, cuidado, que la vamos a subir a la mesa."},
            ],
        },
        {
            "id": "s7", "titulo": "Cierre: la llamada vuelve",
            "kicker": "Cuatro preguntas para planificar", "fondo": "aula",
            "puntos": ["Saber", "Hacer", "Valorar", "Respirar"],
            "nota": "Suena de nuevo el teléfono. Esta vez, Ruth tiene otra respuesta.",
            "lineas": [
                {"id": "s7-1", "quien": "voz", "texto":
                    "Le habla el equipo de seguridad de su banco. Tiene cinco minutos."},
                {"id": "s7-2", "quien": "ruth", "texto":
                    "Ya sé lo que es. Sé lo que tengo que hacer. Sé lo que es correcto. Y sé que puedo respirar antes de responder."},
                {"id": "s7-3", "quien": "ruth", "texto":
                    "Me sobraron cuatro minutos y medio. La próxima vez que planifiquen una clase, pregúntense qué van a saber, hacer, valorar y manejar sus estudiantes. Gracias a nuestros expositores y a ustedes. Damos por cerrado el foro."},
                {"id": "s7-4", "quien": "victoria", "texto":
                    "Gracias, Ruth. Y gracias a quienes nos acompañaron. Nos vemos en la próxima clase."},
            ],
        },
    ],
}

if __name__ == "__main__":
    out = ROOT / "guion" / "guion.json"
    out.write_text(json.dumps(GUION, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(l["texto"].split()) for s in GUION["escenas"] for l in s["lineas"])
    print(f"guion.json escrito: {len(GUION['escenas'])} escenas, "
          f"{sum(len(s['lineas']) for s in GUION['escenas'])} lineas, {words} palabras")
