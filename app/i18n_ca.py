"""
Propósito: Traduce al catalán todo el texto que ve la persona usuaria, sin tocar los datos guardados.
    Se aplica al pintar: los controles de Flet (Text, botones, campos, desplegables, casillas, tooltips) pasan su texto
    por `t()` antes de mostrarlo. Los valores que se guardan en Supabase (categorías, relaciones, eventos) siguen igual.
Dependencias/Tablas: flet. Ninguna tabla.
Contrato de Entrada/Salida:
    t(texto: str) -> str          frase completa del diccionario o, si no está, sustitución de fragmentos conocidos
    activar() -> None             parchea los constructores de Flet (llamar una vez al arrancar, antes de crear controles)
"""
from __future__ import annotations

import flet as ft

# Frases completas (castellano -> catalán)
CA: dict[str, str] = {
    # Login / alta
    "Sabe cómo estarás mañana y reparte tu energía": "Sàpigues com estaràs demà i reparteix la teva energia",
    "Iniciar Sesión": "Inicia la sessió", "Crear Cuenta": "Crea un compte", "Registrarme": "Registra'm",
    "Registra un nuevo usuario en el sistema": "Registra un usuari nou",
    "¿Ya tienes cuenta? Inicia sesión": "Ja tens compte? Inicia la sessió",
    "¿No tienes cuenta? Regístrate aquí": "No tens compte? Registra't aquí",
    "Conectando...": "Connectant...", "Nombre completo": "Nom complet", "Correo electrónico": "Correu electrònic",
    "Contraseña": "Contrasenya", "¿Quién eres?": "Qui ets?",
    "Por favor, completa todos los campos obligatorios.": "Si us plau, omple tots els camps obligatoris.",
    "La contraseña debe tener al menos 6 caracteres.": "La contrasenya ha de tenir almenys 6 caràcters.",
    "No se pudo crear la cuenta. Revisa el correo o la conexión.": "No s'ha pogut crear el compte. Revisa el correu o la connexió.",
    "Correo o contraseña incorrectos.": "Correu o contrasenya incorrectes.",
    "Usuario creado en Auth, pero falló al guardar en tablas (revisa RLS).": "Usuari creat, però no s'ha pogut desar a les taules (revisa l'RLS).",
    "Profesional de la unidad de EM": "Professional de la unitat d'EM", "Persona con EM": "Persona amb EM",
    "Familia o entorno": "Família o entorn", "Probar sin cuenta (datos de ejemplo)": "Prova-ho sense compte (dades d'exemple)",
    "Unidad de EM": "Unitat d'EM", "Paciente": "Pacient", "Familiar": "Familiar", "Cerrar sesión": "Tanca la sessió",
    "No encontramos tu perfil en Users. Vuelve a registrarte.": "No trobem el teu perfil. Torna't a registrar.",
    # Pestañas
    "Mañana": "Demà", "Registrar": "Registrar", "Patrones": "Patrons", "Los míos": "Els meus", "Gastos": "Despeses",
    "Perfil": "Perfil", "Mensajes": "Missatges", "Semáforo": "Semàfor", "Ficha": "Fitxa", "Informe de visita": "Informe de visita",
    "Volver": "Tornar", "Atrás": "Enrere", "Médico": "Metge/ssa", "Profesional": "Professional",
    # Riesgo
    "Riesgo bajo": "Risc baix", "Riesgo medio": "Risc mitjà", "Riesgo alto": "Risc alt", "Sin datos": "Sense dades",
    "Mañana puede ser un día duro": "Demà pot ser un dia dur", "Mañana, energía justa": "Demà, energia justa",
    "Mañana pinta bien": "Demà pinta bé", "Aún no hay registros": "Encara no hi ha registres",
    "Registra cómo estás hoy y mañana te diremos cómo pinta.": "Registra com estàs avui i et direm com pinta demà.",
    "Sigue con tu rutina: lo estás haciendo bien.": "Segueix amb la teva rutina: ho estàs fent bé.",
    # Síntomas
    "Visión borrosa": "Visió borrosa", "Dolor en el ojo": "Dolor a l'ull", "Visión doble": "Visió doble",
    "Hormigueo": "Formigueig", "Debilidad": "Debilitat", "Mareo": "Mareig", "Vejiga": "Bufeta", "Niebla mental": "Boira mental",
    # Consejos
    "Intenta acostarte un poco antes esta noche.": "Intenta anar a dormir una mica abans aquesta nit.",
    "Una rutina tranquila antes de dormir ayuda a descansar.": "Una rutina tranquil·la abans de dormir ajuda a descansar.",
    "Reserva un rato para ti y deja lo que no sea urgente.": "Reserva una estona per a tu i deixa el que no sigui urgent.",
    "Mañana dosifica: alterna actividad y descanso.": "Demà dosifica't: alterna activitat i descans.",
    "Haz lo importante a primera hora y busca sitios frescos.": "Fes el que és important a primera hora i busca llocs frescos.",
    "Ten agua fresca a mano y evita las horas de más calor.": "Tingues aigua fresca a mà i evita les hores de més calor.",
    "Planifica un día más suave y pide ayuda si la necesitas.": "Planifica un dia més suau i demana ajuda si la necessites.",
    "Apunta cómo evolucionan los síntomas; si duran más de 24 h, llama a tu enfermera.": "Apunta com evolucionen els símptomes; si duren més de 24 h, truca a la teva infermera.",
    "Ofrécete a hacer la compra o los recados de la tarde.": "Ofereix-te a fer la compra o els encàrrecs de la tarda.",
    "Si salís, mejor a primera hora o al atardecer.": "Si sortiu, millor a primera hora o al vespre.",
    "Pregúntale qué le vendría bien, sin insistir.": "Pregunta-li què li aniria bé, sense insistir.",
    "Un plan tranquilo y corto le sentará mejor que uno largo.": "Un pla tranquil i curt li anirà millor que un de llarg.",
    "Ayuda con alguna tarea pesada de casa.": "Ajuda amb alguna feina pesada de casa.",
    "Mañana es un buen día para hacer algo juntos.": "Demà és un bon dia per fer alguna cosa junts.",
    "Recuérdale que no se pase: lo pagaría pasado mañana.": "Recorda-li que no s'hi passi: ho pagaria demà passat.",
    # Motivos
    "Hoy has tenido mucho cansancio": "Avui has tingut molt de cansament", "Hoy has tenido buen día": "Avui has tingut un bon dia",
    "Arrastras cansancio de estos días": "Arrossegues cansament d'aquests dies", "Estos días has ido bien": "Aquests dies has anat bé",
    "Has dormido poco": "Has dormit poc", "Has dormido bien": "Has dormit bé", "El sueño no ha sido reparador": "La son no ha estat reparadora",
    "Has descansado bien": "Has descansat bé", "Hoy has tenido estrés": "Avui has tingut estrès",
    "Hoy has tenido un día tranquilo": "Avui has tingut un dia tranquil", "Te has movido más de lo habitual": "T'has mogut més del que és habitual",
    "Has dosificado la actividad": "Has dosificat l'activitat", "Hoy has notado síntomas": "Avui has notat símptomes",
    "Sin síntomas hoy": "Sense símptomes avui", "Hay síntomas que duran más de un día": "Hi ha símptomes que duren més d'un dia",
    "Mañana hará calor": "Demà farà calor", "Mañana hará fresco": "Demà farà fresc",
    "Mañana sube mucho la temperatura": "Demà puja molt la temperatura", "Mañana baja la temperatura": "Demà baixa la temperatura",
    "Tienes síntomas que duran más de 24 horas: llama a tu enfermera de referencia.": "Tens símptomes que duren més de 24 hores: truca a la teva infermera de referència.",
    # Demà
    "Kairos no diagnostica: te ayuda a repartir tu energía. Ante la duda, llama a tu unidad.": "Kairos no diagnostica: t'ajuda a repartir la teva energia. Davant del dubte, truca a la teva unitat.",
    "Llama al 112 o ve a urgencias": "Truca al 112 o ves a urgències",
    "Lo que nos has contado puede ser una urgencia. No esperes a mañana.": "El que ens has explicat pot ser una urgència. No esperis a demà.",
    "Lo que nos cuentas puede ser una urgencia. No esperes a mañana.": "El que ens expliques pot ser una urgència. No esperis a demà.",
    "Llamar al 112": "Trucar al 112", "Podría ser un brote": "Podria ser un brot",
    "Llevas más de 24 horas con síntomas. Llama hoy a tu enfermera de referencia de EM. Tu unidad ya lo ve marcado en rojo.":
        "Portes més de 24 hores amb símptomes. Truca avui a la teva infermera de referència d'EM. La teva unitat ja ho veu marcat en vermell.",
    "Cuéntanos tu día y te diremos cómo estarás mañana": "Explica'ns el teu dia i et direm com estaràs demà",
    "La previsión sale de lo que nos cuentas hoy (cansancio, sueño, estrés y síntomas) y del tiempo de mañana.":
        "La previsió surt del que ens expliques avui (cansament, son, estrès i símptomes) i del temps de demà.",
    "¿Por qué?": "Per què?", "Tu plan para mañana": "El teu pla per a demà", "Tu batería para mañana": "La teva bateria per a demà",
    "Aún no has contado cómo ha ido hoy.": "Encara no ens has explicat com ha anat avui.",
    "Registrar mi día (1 minuto)": "Registrar el meu dia (1 minut)",
    # Registrar
    "Pérdida brusca de visión": "Pèrdua brusca de visió", "No puedo mover un lado del cuerpo": "No puc moure un costat del cos",
    "Me cuesta hablar o tragar": "Em costa parlar o empassar", "Fiebre alta y empeoramiento": "Febre alta i empitjorament",
    "He estado menos alerta": "He estat menys alerta", "He tenido que limitar lo que hago fuera de casa": "He hagut de limitar el que faig fora de casa",
    "Me ha costado mantener el esfuerzo físico mucho rato": "M'ha costat mantenir l'esforç físic molta estona",
    "He podido hacer menos tareas que requieren esfuerzo físico": "He pogut fer menys tasques que demanen esforç físic",
    "Me ha costado concentrarme": "M'ha costat concentrar-me", "Nunca": "Mai", "Pocas veces": "Poques vegades",
    "A veces": "A vegades", "A menudo": "Sovint", "Casi siempre": "Gairebé sempre",
    "¿Cuánto cansancio has tenido hoy?": "Quant cansament has tingut avui?", "¿Cuánto dormiste anoche?": "Quant vas dormir ahir a la nit?",
    "¿Y el estrés de hoy?": "I l'estrès d'avui?", "Poco, con energía": "Poc, amb energia", "Algo": "Una mica", "Bastante": "Bastant",
    "Muchísimo, agotamiento": "Moltíssim, esgotament", "Menos de 5 h": "Menys de 5 h", "Más de 8 h": "Més de 8 h",
    "Tranquilo": "Tranquil", "Normal": "Normal", "Mucho": "Molt", "Nada nuevo, guardar": "Res de nou, desar", "Listo, guardar": "Fet, desar",
    "¿Has notado alguno de estos síntomas?": "Has notat algun d'aquests símptomes?", "Marca todos los que notes hoy.": "Marca tots els que notis avui.",
    "En las últimas 4 semanas, por la fatiga…": "Les últimes 4 setmanes, per la fatiga…",
    "Señales de urgencia (si te pasa, llama al 112)": "Senyals d'urgència (si et passa, truca al 112)",
    "¿Crees que estás teniendo un brote?": "Creus que estàs tenint un brot?",
    "Síntomas nuevos o que empeoran y duran más de un día. Avisaremos a tu unidad y ellos lo confirmarán.":
        "Símptomes nous o que empitjoren i duren més d'un dia. Avisarem la teva unitat i ells ho confirmaran.",
    "Sí, creo que tengo un brote": "Sí, crec que tinc un brot", "No se ha podido guardar": "No s'ha pogut desar",
    "Comprueba la conexión e inténtalo otra vez.": "Comprova la connexió i torna-ho a provar.",
    "¿Cómo de buena es tu salud hoy? (0 = la peor, 100 = la mejor)": "Com de bona és la teva salut avui? (0 = la pitjor, 100 = la millor)",
    "Si algo ha cambiado (por ejemplo, un síntoma nuevo), puedes registrar otra vez.": "Si alguna cosa ha canviat (per exemple, un símptoma nou), pots tornar a registrar.",
    "Llevas más de 24 h con síntomas": "Portes més de 24 h amb símptomes",
    "Puede ser un brote. Llama hoy a tu enfermera de referencia de EM. Tu unidad lo verá marcado en rojo y tu familia recibirá el aviso.":
        "Pot ser un brot. Truca avui a la teva infermera de referència d'EM. La teva unitat ho veurà marcat en vermell i la teva família rebrà l'avís.",
    "¡Guardado!": "Desat!", "Ver mi plan para mañana": "Veure el meu pla per a demà", "Cuestionario del mes (2 minutos)": "Qüestionari del mes (2 minuts)",
    "Ayuda a tu unidad a comparar tu fatiga con la de otras visitas.": "Ajuda la teva unitat a comparar la teva fatiga amb la d'altres visites.",
    "Tu unidad lo verá en tu próximo informe de visita.": "La teva unitat ho veurà al teu proper informe de visita.",
    "Volver a intentarlo": "Tornar-ho a provar", "Guardar cuestionario": "Desar el qüestionari", "Hoy ya está registrado": "Avui ja està registrat",
    "Registrar otra vez": "Registrar de nou", "Hacerlo ahora": "Fer-ho ara", "¡Gracias!": "Gràcies!",
    # Patrons
    "Último mes": "Últim mes", "Últimos 3 meses": "Últims 3 mesos",
    "Vas mejor: has tenido menos días duros que en el periodo anterior.": "Vas millor: has tingut menys dies durs que el període anterior.",
    "Has tenido más días duros que en el periodo anterior. Coméntalo en tu próxima visita.": "Has tingut més dies durs que el període anterior. Comenta-ho a la propera visita.",
    "Has tenido más o menos los mismos días duros que en el periodo anterior.": "Has tingut més o menys els mateixos dies durs que el període anterior.",
    "Tus patrones": "Els teus patrons",
    "Las noches que duermes 7 horas o más, al día siguiente te encuentras mejor.": "Les nits que dorms 7 hores o més, l'endemà et trobes millor.",
    "En días de calor, refrescarte y dejar lo pesado para primera hora te puede ayudar.": "Els dies de calor, refrescar-te i deixar el que és pesat per a primera hora et pot ajudar.",
    "Son patrones de tus propios registros, no un diagnóstico. Coméntalos con tu equipo de EM.": "Són patrons dels teus propis registres, no un diagnòstic. Comenta'ls amb el teu equip d'EM.",
    "Cómo han ido tus días": "Com han anat els teus dies", "Lo que más te cansa": "El que més et cansa",
    "Aún no hay suficientes días para ver patrones. Sigue registrando: en dos semanas empezarás a verlos.": "Encara no hi ha prou dies per veure patrons. Continua registrant: en dues setmanes els començaràs a veure.",
    "¿Quieres ver cómo se verá? Puedes cargar 90 días de ejemplo en tu cuenta.": "Vols veure com quedarà? Pots carregar 90 dies d'exemple al teu compte.",
    "Tu cansancio y el calor (últimos 30 días)": "El teu cansament i la calor (últims 30 dies)", "Cansancio": "Cansament",
    "Temperatura (en rojo: más de 28 °C o cambio brusco)": "Temperatura (en vermell: més de 28 °C o canvi brusc)",
    "Mira si las barras altas de arriba coinciden con las rojas de abajo.": "Mira si les barres altes de dalt coincideixen amb les vermelles de baix.",
    "En este periodo no vemos nada que te canse claramente más que el resto de días.": "En aquest període no veiem res que et cansi clarament més que la resta de dies.",
    "Lo que te ayuda": "El que t'ajuda", "No se han podido calcular tus patrones ahora mismo.": "Ara mateix no s'han pogut calcular els teus patrons.",
    "Día bueno": "Dia bo", "Regular": "Regular", "Día duro": "Dia dur", "Sin registro": "Sense registre", "Cargar ejemplo": "Carregar exemple",
    # Els meus
    "Pareja": "Parella", "Hijo/a": "Fill/a", "Madre/Padre": "Mare/Pare", "Hermano/a": "Germà/ana", "Otro familiar": "Un altre familiar",
    "Amistad": "Amistat", "Cuidador/a": "Cuidador/a", "Ya no compartes nada con esa persona.": "Ja no comparteixes res amb aquesta persona.",
    "No se ha podido guardar la nota.": "No s'ha pogut desar la nota.", "Mensaje enviado.": "Missatge enviat.",
    "¿Algo que quieras recordar de hoy?": "Alguna cosa que vulguis recordar d'avui?", "Ej.: ha venido mi hermana a comer": "P. ex.: la meva germana ha vingut a dinar",
    "Compartir esta nota con mi familia": "Compartir aquesta nota amb la meva família",
    "Correo de tu familiar (con cuenta de Familiar)": "Correu del teu familiar (amb compte de Familiar)",
    "¿Qué es para ti?": "Què és per a tu?", "Escribe un mensaje": "Escriu un missatge", "Para": "Per a", "Nota guardada.": "Nota desada.",
    "Nota de hoy": "Nota d'avui", "Tu enfermera de referencia sigue siendo por teléfono; los mensajes no son para urgencias.":
        "La teva infermera de referència continua sent per telèfon; els missatges no són per a urgències.",
    "Mi gente": "La meva gent", "Nunca ven tus síntomas ni tus gastos.": "Mai no veuen els teus símptomes ni les teves despeses.",
    "Añadir a alguien": "Afegir algú", "Aprendido de tus notas": "Après de les teves notes", "No se ha podido cargar ahora mismo.": "Ara mateix no s'ha pogut carregar.",
    "Guardar nota": "Desar la nota", "Añadir": "Afegir", "Aún no hay mensajes.": "Encara no hi ha missatges.",
    "Dejar de compartir con esta persona": "Deixar de compartir amb aquesta persona", "Alguien": "Algú",
    "Ve mi previsión de mañana y mis avisos": "Veu la meva previsió de demà i els meus avisos",
    "Ve las notas que marco como compartidas": "Veu les notes que marco com a compartides",
    "estar con los tuyos": "estar amb els teus", "el trabajo": "la feina", "el sueño": "la son", "el calor": "la calor",
    # Despeses
    "Taxi o transporte": "Taxi o transport", "Fisioterapia": "Fisioteràpia", "Farmacia": "Farmàcia", "Ayuda en casa": "Ajuda a casa",
    "Aire acondicionado": "Aire condicionat", "Psicología": "Psicologia", "Adaptar la casa": "Adaptar la casa", "Otros": "Altres",
    "Solicitud": "Sol·licitud", "Has entregado la solicitud.": "Has lliurat la sol·licitud.", "Visita del SEVAD": "Visita de valoració",
    "Una persona del SEVAD viene a casa a valorar qué necesitas.": "Una persona ve a casa a valorar què necessites.",
    "Resolución del grado": "Resolució del grau", "Te llega una carta con tu grado (I, II o III).": "T'arriba una carta amb el teu grau (I, II o III).",
    "Plan (PIA)": "Pla (PIA)", "Servicios sociales pactan contigo qué ayuda recibes.": "Serveis socials pacten amb tu quina ajuda reps.",
    "Cobro": "Cobrament", "Empiezas a recibir la ayuda.": "Comences a rebre l'ajuda.",
    "Elige qué has pagado y escribe el importe.": "Tria què has pagat i escriu l'import.",
    "Apuntado. Tu unidad lo verá en el informe de la visita.": "Apuntat. La teva unitat ho veurà a l'informe de la visita.",
    "No se ha podido guardar.": "No s'ha pogut desar.", "Importe en €": "Import en €", "No se ha podido guardar. Inténtalo otra vez.": "No s'ha pogut desar. Torna-ho a provar.",
    "Es tuyo: te sirve para tus trámites y tu unidad lo ve en la visita.": "És teu: et serveix per als teus tràmits i la teva unitat ho veu a la visita.",
    "Apuntar un gasto": "Apuntar una despesa", "¿Qué has pagado?": "Què has pagat?", "Hoy, por el cansancio, he tenido que…": "Avui, pel cansament, he hagut de…",
    "Tus ayudas: Ley de Dependencia": "Els teus ajuts: Llei de Dependència",
    "Da ayudas (dinero o servicios) si necesitas ayuda para el día a día. El trámite tiene 5 fases:": "Dona ajuts (diners o serveis) si necessites ajuda per al dia a dia. El tràmit té 5 fases:",
    "Tus gastos": "Les teves despeses", "Guardar": "Desar", "Faltar al trabajo": "Faltar a la feina", "Cancelar un plan": "Cancel·lar un pla",
    "No se han podido cargar tus gastos ahora mismo.": "Ara mateix no s'han pogut carregar les teves despeses.",
    "Me ha llegado una carta: siguiente fase": "M'ha arribat una carta: fase següent",
    # Onboarding / perfil
    "Caminar por la mañana": "Caminar al matí", "Nadar": "Nedar", "Siesta corta": "Migdiada curta", "Yoga suave": "Ioga suau",
    "Bici estática": "Bici estàtica", "Estiramientos": "Estiraments", "Meditar o respirar": "Meditar o respirar", "Leer": "Llegir",
    "Trabajar": "Treballar", "Tareas de casa": "Feines de casa", "Cocinar": "Cuinar", "Hacer la compra": "Fer la compra",
    "Cuidar de otros": "Cuidar d'altres", "Jardinería": "Jardineria", "Salir con amigos": "Sortir amb amics", "Música o pintar": "Música o pintar",
    "Usar el tiempo de mi provincia para la previsión": "Fer servir el temps de la meva província per a la previsió",
    "Compartir mis registros con mi unidad de EM": "Compartir els meus registres amb la meva unitat d'EM",
    "Poder compartir mi previsión y avisos con mi familia": "Poder compartir la meva previsió i els avisos amb la meva família",
    "Falta elegir provincia, sexo y año de nacimiento.": "Falta triar província, sexe i any de naixement.",
    "No se ha podido guardar. Revisa la conexión.": "No s'ha pogut desar. Revisa la connexió.",
    "Móvil para el aviso diario (opcional)": "Mòbil per a l'avís diari (opcional)",
    "Kairos te ayuda a saber cómo estarás mañana y a repartir tu energía. Solo para personas con EM diagnosticada.":
        "Kairos t'ajuda a saber com estaràs demà i a repartir la teva energia. Només per a persones amb EM diagnosticada.",
    "Tus datos": "Les teves dades", "¿Dónde vives? Por ahora Kairos funciona en Cataluña.": "On vius? De moment Kairos funciona a Catalunya.",
    "Sobre ti": "Sobre tu", "¿Qué te gusta hacer? Kairos solo te propondrá cosas de esta lista.": "Què t'agrada fer? Kairos només et proposarà coses d'aquesta llista.",
    "Aviso diario para registrar tu día": "Avís diari per registrar el teu dia",
    "Por WhatsApp con botones (3 preguntas). Lo que contestes aparece en la app.": "Per WhatsApp amb botons (3 preguntes). El que responguis apareix a l'app.",
    "Tú decides qué datos usamos": "Tu decideixes quines dades fem servir", "Año de nacimiento": "Any de naixement", "Empezar": "Començar",
    "Cancelar": "Cancel·lar", "Femenino": "Femení", "Masculino": "Masculí", "Ya tenías esos días o no se ha podido cargar.": "Ja tenies aquests dies o no s'ha pogut carregar.",
    "Nombre": "Nom", "Correo": "Correu", "Provincia": "Província", "Sexo": "Sexe", "Actividades": "Activitats", "Aviso diario": "Avís diari",
    "Mi EM (lo pone tu unidad a partir de tu historia clínica)": "La meva EM (ho omple la teva unitat a partir de la teva història clínica)",
    "Tipo": "Tipus", "Año del diagnóstico": "Any del diagnòstic", "Tratamiento": "Tractament", "Otras condiciones": "Altres condicions",
    "Mi unidad de EM": "La meva unitat d'EM", "Enfermera de referencia: 932 483 000": "Infermera de referència: 932 483 000", "Probar Kairos": "Provar Kairos",
    "Puedes cargar 90 días de ejemplo para ver patrones y previsiones desde hoy.": "Pots carregar 90 dies d'exemple per veure patrons i previsions des d'avui.",
    "Cambiar mis datos": "Canviar les meves dades", "Cargar 90 días de ejemplo": "Carregar 90 dies d'exemple",
    "Aún no estás vinculado a ninguna unidad.": "Encara no estàs vinculat/da a cap unitat.",
    # Familiar
    "¡Ánimo! Estoy aquí para lo que necesites.": "Ànims! Soc aquí per al que necessitis.", "Mañana me encargo yo de la compra.": "Demà m'encarrego jo de la compra.",
    "¿Te apetece que te llame luego?": "Et ve de gust que et truqui després?", "No se ha podido enviar.": "No s'ha pogut enviar.",
    "Solo ves lo que la persona decide compartir: nunca sus síntomas ni sus gastos.": "Només veus el que la persona decideix compartir: mai els seus símptomes ni les seves despeses.",
    "Le hemos recomendado llamar al 112.": "Li hem recomanat trucar al 112.",
    "Lleva más de 24 h con síntomas. Le hemos recomendado llamar hoy a su unidad de EM.": "Porta més de 24 h amb símptomes. Li hem recomanat trucar avui a la seva unitat d'EM.",
    "Cómo puedes ayudar": "Com pots ajudar", "Aún nadie comparte su estado contigo.": "Encara ningú no comparteix el seu estat amb tu.",
    # Semàfor
    "Síntomas > 24 h: llamar": "Símptomes > 24 h: trucar", "Riesgo alto mañana": "Risc alt demà", "Estable": "Estable",
    "No se ha podido dar de baja.": "No s'ha pogut donar de baixa.", "Correo del paciente (ya registrado en Kairos)": "Correu del pacient (ja registrat a Kairos)",
    "Pacientes": "Pacients", "Avisos abiertos": "Avisos oberts", "Registraron ayer u hoy": "Han registrat ahir o avui",
    "Unidad de EM · Semáforo de pacientes": "Unitat d'EM · Semàfor de pacients", "Sí, dar de baja": "Sí, donar de baixa",
    "Aún no tienes pacientes. Añádelos con su correo.": "Encara no tens pacients. Afegeix-los amb el seu correu.", "Añadir paciente": "Afegir pacient",
    "El paciente se registra en Kairos con su correo; después lo añades aquí.": "El pacient es registra a Kairos amb el seu correu; després l'afegeixes aquí.",
    "Dar de baja del seguimiento": "Donar de baixa del seguiment", "Cansancio 14 días": "Cansament 14 dies", "Registro 30 d": "Registre 30 d",
    # Fitxa
    "Remitente-recurrente": "Remitent-recurrent", "Secundaria progresiva": "Secundària progressiva", "Primaria progresiva": "Primària progressiva",
    "Síndrome clínico aislado": "Síndrome clínica aïllada", "Depresión": "Depressió", "Ansiedad": "Ansietat", "Hipertensión": "Hipertensió",
    "Diabetes": "Diabetis", "Colesterol alto": "Colesterol alt", "Enfermedad del corazón": "Malaltia del cor", "Epilepsia": "Epilèpsia",
    "Enfermedad pulmonar": "Malaltia pulmonar", "Tiroides": "Tiroide", "Migraña": "Migranya", "Dolor crónico": "Dolor crònic", "Apnea del sueño": "Apnea del son",
    "Ficha guardada.": "Fitxa desada.", "No se ha podido guardar la ficha (¿vínculo activo?).": "No s'ha pogut desar la fitxa (vincle actiu?).",
    "Mensaje enviado al paciente.": "Missatge enviat al pacient.", "Escribe un mensaje.": "Escriu un missatge.",
    "Barthel y HADS deben ser números.": "Barthel i HADS han de ser números.", "Lo que cuenta el paciente": "El que explica el pacient", "Edad": "Edat",
    "Tratamiento modificador": "Tractament modificador", "Notas de la unidad": "Notes de la unitat",
    "Ficha clínica (la edita la unidad; el paciente la ve en su perfil)": "Fitxa clínica (l'edita la unitat; el pacient la veu al seu perfil)",
    "Episodios para confirmar (síntomas > 24 h: la app avisa, la unidad decide)": "Episodis per confirmar (símptomes > 24 h: l'app avisa, la unitat decideix)",
    "Últimos 7 días": "Últims 7 dies", "Mensaje al paciente (extra: el contacto habitual es la enfermera por teléfono)": "Missatge al pacient (extra: el contacte habitual és la infermera per telèfon)",
    "Aún no tienes pacientes.": "Encara no tens pacients.", "Sin síntomas registrados.": "Sense símptomes registrats.", "Guardar ficha": "Desar la fitxa",
    "Brote": "Brot", "Pseudobrote": "Pseudobrot", "Descartado": "Descartat", "Tipo de EM": "Tipus d'EM", "Sin avisos de síntomas > 24 h.": "Sense avisos de símptomes > 24 h.",
    "Pendiente": "Pendent", "El paciente cree que tiene un brote": "El pacient creu que té un brot", "Urgencia": "Urgència", "Lo marca": "Ho marca",
    # Informe
    "¿Cómo duerme?": "Com dorm?", "¿Le afecta el calor?": "L'afecta la calor?", "¿Aciertan los avisos?": "Encerten els avisos?", "¿Cuánto gasta?": "Quant gasta?",
    "Muy poco": "Molt poc", "Poco": "Poc", "Muchísimo": "Moltíssim",
    "MFIS-5 (0-20, más = más fatiga) · mensual": "MFIS-5 (0-20, més = més fatiga) · mensual", "FSS (1-7) · mensual": "FSS (1-7) · mensual",
    "EQ-5D EVA (0-100, más = mejor) · cada 3 meses": "EQ-5D EVA (0-100, més = millor) · cada 3 mesos", "Barthel (0-100) · cada 3 meses": "Barthel (0-100) · cada 3 mesos",
    "HADS depresión (0-21; ≥ 8 posible depresión) · cada 3 meses": "HADS depressió (0-21; ≥ 8 possible depressió) · cada 3 mesos",
    "Pregunta por los datos de este paciente": "Pregunta per les dades d'aquest pacient", "Pocos datos para ver disparadores.": "Poques dades per veure desencadenants.",
    "Pregunta por los datos (asistente por reglas, sin IA externa)": "Pregunta per les dades (assistent per regles, sense IA externa)",
    "Más indicadores": "Més indicadors",
    "Aún no hay cuestionarios guardados: la app los pedirá cada mes (MFIS-5/FSS) y cada 3 meses (EQ-5D, Barthel, HADS).": "Encara no hi ha qüestionaris: l'app els demanarà cada mes (MFIS-5/FSS) i cada 3 mesos (EQ-5D, Barthel, HADS).",
    "Este paciente aún no tiene registros.": "Aquest pacient encara no té registres.", "Días malos al mes": "Dies dolents al mes",
    "Disparador principal": "Desencadenant principal", "Gasto de bolsillo": "Despesa de butxaca", "Sin datos suficientes.": "Sense prou dades.",
    "Temperatura": "Temperatura", "Sueño": "Son", "Calendario de cansancio": "Calendari de cansament", "Cansancio y temperatura": "Cansament i temperatura",
    "Periodo": "Període", "sin periodo anterior": "sense període anterior", "Aún sin gastos registrados": "Encara sense despeses registrades",
    "Resumen automático para la visita": "Resum automàtic per a la visita", "Ficha de 1 página (PDF)": "Fitxa d'1 pàgina (PDF)", "Ver ficha clínica": "Veure la fitxa clínica",
    "Cansancio medio": "Cansament mitjà", "Racha más larga de días malos": "Ratxa més llarga de dies dolents", "Sensibilidad al calor": "Sensibilitat a la calor",
    "días > 28 °C o salto > 6 °C": "dies > 28 °C o salt > 6 °C", "Adherencia": "Adherència", "días registrados": "dies registrats",
    "Impacto funcional": "Impacte funcional", "trabajo perdido / planes cancelados": "feina perduda / plans cancel·lats",
    "Fue día malo": "Va ser dia dolent", "No fue día malo": "No va ser dia dolent", "Avisamos riesgo alto": "Vam avisar de risc alt",
    "falsa alarma": "falsa alarma", "No avisamos": "No vam avisar", "día malo sin aviso": "dia dolent sense avís", "Aviso de riesgo alto": "Avís de risc alt",
    "Qué pasa al día siguiente": "Què passa l'endemà", "Qué le sube el cansancio": "Què li fa pujar el cansament", "¿Acertaron los avisos?": "Van encertar els avisos?",
    "Gasto de bolsillo por mes": "Despesa de butxaca per mes", "Cuestionarios": "Qüestionaris", "Escala": "Escala", "Ahora": "Ara", "Antes": "Abans",
    "El contacto habitual sigue siendo por teléfono; el chat es un extra para no sobrecargar a la unidad.": "El contacte habitual continua sent per telèfon; el xat és un extra per no sobrecarregar la unitat.",
    "Enfermera de referencia de EM": "Infermera de referència d'EM", "Abrir PDF": "Obrir el PDF",
    "Dormir poco (< 6 h)": "Dormir poc (< 6 h)", "Calor o cambio brusco de temperatura": "Calor o canvi brusc de temperatura", "Estrés alto": "Estrès alt",
    "Pasarse de actividad el día antes": "Passar-se d'activitat el dia abans", "Días con síntomas": "Dies amb símptomes",
    "Sin registros en el periodo.": "Sense registres en el període.", "Periodo estable, sin cambios relevantes.": "Període estable, sense canvis rellevants.",
    "No hay datos en este periodo.": "No hi ha dades en aquest període.",
    "En este periodo no hay noches cortas suficientes para comparar.": "En aquest període no hi ha prou nits curtes per comparar.",
    "Puedo responder sobre: sueño, calor, avisos, adherencia, gastos, trabajo, desencadenantes, brotes, tendencia y cuestionarios.":
        "Puc respondre sobre: son, calor, avisos, adherència, despeses, feina, desencadenants, brots, tendència i qüestionaris.",
    "Mira lo que ha pasado en el periodo.": "Mira què ha passat en el període.",
    "Predict Demo": "Predict Demo", "Kairos": "Kairos",
}

# Fragmentos de frases con datos (f-strings). Se sustituyen dentro del texto final, de más largo a más corto.
FRAG: list[tuple[str, str]] = [
    (" · Paciente", " · Pacient"), (" · Familia", " · Família"), (" · Unidad de EM", " · Unitat d'EM"), (" de 8 (", " de 8 ("),
    ("Por lo que nos has contado: ", "Pel que ens has explicat: "), (" y ", " i "),
    ("Mañana · ", "Demà · "), ("Hola, ", "Hola, "), ("Llamar a mi unidad · ", "Trucar a la meva unitat · "),
    ("Bienvenida/o a Kairos, ", "Benvingut/da a Kairos, "), ("Cargados ", "S'han carregat "), (" días de ejemplo.", " dies d'exemple."),
    ("Tienes ", "Tens "), (" días registrados.", " dies registrats."), ("Faltan ", "Falten "), (" respuestas", " respostes"), ("Pregunta ", "Pregunta "),
    ("Has escrito ", "Has escrit "), (" veces sobre ", " vegades sobre "), (". Kairos lo tendrá en cuenta para tus patrones.", ". Kairos ho tindrà en compte per als teus patrons."),
    (" Kairos entiende: ", " Kairos entén: "), (" (unidad)", " (unitat)"), ("Tú, a ", "Tu, a "),
    ("Guardado: ", "Desat: "), ("Este mes (", "Aquest mes ("), (") has gastado", ") has gastat"), ("Este mes: ", "Aquest mes: "),
    (" días sin poder trabajar · ", " dies sense poder treballar · "), (" planes cancelados", " plans cancel·lats"), ("  · Estás aquí", "  · Ets aquí"),
    (" te ha avisado", " t'ha avisat"), (" aún no ha registrado ningún día.", " encara no ha registrat cap dia."), ("Enviar ánimo a ", "Enviar ànims a "),
    (" no comparte su previsión contigo ahora mismo.", " ara mateix no comparteix la seva previsió amb tu."), ("Así estará ", "Així estarà "), (" mañana", " demà"),
    ("Actualizado ", "Actualitzat "), ("Notas que ", "Notes que "), (" comparte", " comparteix"),
    ("Pídele a la persona con EM que te añada desde «Los míos» con tu correo: ", "Demana a la persona amb EM que t'afegeixi des d'«Els meus» amb el teu correu: "),
    (" ya no está en tu panel. Sus datos se conservan.", " ja no és al teu tauler. Les seves dades es conserven."), ("¿Dar de baja a ", "Donar de baixa "),
    ("Desencadenante principal: ", "Desencadenant principal: "), ("No se ha podido cargar: ", "No s'ha pogut carregar: "), (" de ", " de "),
    ("Episodio del ", "Episodi del "), (" marcado como ", " marcat com a "), ("Barthel 0-100 (último: ", "Barthel 0-100 (últim: "), ("HADS-D 0-21 (último: ", "HADS-D 0-21 (últim: "),
    ("Comorbilidades (", "Comorbiditats ("), (") · cada una suma ≈ +0,18 de EDSS (Zhang 2018); la depresión es el factor más ligado a la fatiga (Berrigan 2016)",
                                              ") · cadascuna suma ≈ +0,18 d'EDSS (Zhang 2018); la depressió és el factor més lligat a la fatiga (Berrigan 2016)"),
    ("Mensaje para ", "Missatge per a "), ("Ficha · ", "Fitxa · "), (" años", " anys"), ("PDF listo: ", "PDF a punt: "), ("No se ha podido generar el PDF: ", "No s'ha pogut generar el PDF: "),
    ("Informe de visita · ", "Informe de visita · "), (" % de los días registrados", " % dels dies registrats"), ("antes ", "abans "), (" días malos/mes", " dies dolents/mes"),
    (" puntos de cansancio", " punts de cansament"), ("Del ", "Del "), (" al ", " al "),
    (" · comparado con el periodo anterior · día malo = cansancio ≥ 7/10", " · comparat amb el període anterior · dia dolent = cansament ≥ 7/10"),
    (" noches < 6 h", " nits < 6 h"), (" · cansancio tras dormir poco ", " · cansament després de dormir poc "), (" frente a ", " davant de "), (" días / ", " dies / "), (" planes", " plans"),
    (" % de los avisos de riesgo alto acabaron en día malo", " % dels avisos de risc alt van acabar en dia dolent"), (" % de los días malos no tuvieron aviso", " % dels dies dolents no van tenir avís"),
    ("No se ha podido generar el informe: ", "No s'ha pogut generar l'informe: "), (" ha tenido ", " ha tingut "), (" días malos (cansancio ≥ 7), ", " dies dolents (cansament ≥ 7), "),
    (" al mes; tendencia ", " al mes; tendència "), ("sin periodo previo para comparar", "sense període previ per comparar"), ("Cansancio medio ", "Cansament mitjà "),
    ("); racha más larga de días malos: ", "); ratxa més llarga de dies dolents: "), ("Su principal desencadenante es «", "El seu desencadenant principal és «"), (" puntos).", " punts)."),
    ("Sensible al calor (efecto Uhthoff): +", "Sensible a la calor (efecte Uhthoff): +"), (" puntos en días > 28 °C o con saltos > 6 °C.", " punts en dies > 28 °C o amb salts > 6 °C."),
    ("Gasto de bolsillo: ", "Despesa de butxaca: "), (" €/mes (referencia SEN 583-1.500 €/mes).", " €/mes (referència SEN 583-1.500 €/mes)."), ("Sensibilidad al calor: ", "Sensibilitat a la calor: "),
    (" puntos más de cansancio en días > 28 °C o con saltos > 6 °C.", " punts més de cansament en dies > 28 °C o amb salts > 6 °C."),
    (" % de los avisos de riesgo alto acabaron en día malo y ", " % dels avisos de risc alt van acabar en dia dolent i "), (" % de los días malos no tuvieron aviso.", " % dels dies dolents no van tenir avís."),
    ("Ha registrado el ", "Ha registrat el "), (" % de los días del periodo.", " % dels dies del període."), ("Días de trabajo perdidos: ", "Dies de feina perduts: "), ("; planes cancelados: ", "; plans cancel·lats: "),
    ("Racha más larga de días malos: ", "Ratxa més llarga de dies dolents: "), (" días. Los brotes se vigilan con la regla de síntomas > 24 h y los confirma la unidad.", " dies. Els brots es vigilen amb la regla de símptomes > 24 h i els confirma la unitat."),
    ("Días malos: ", "Dies dolents: "), (" al mes (antes ", " al mes (abans "), ("); tendencia ", "); tendència "), ("Fiabilidad: ", "Fiabilitat: "),
    (" % de los avisos acabaron en día malo; adherencia ", " % dels avisos van acabar en dia dolent; adherència "), (" (baja: leer con cautela).", " (baixa: llegir amb cautela)."),
    ("Duerme ", "Dorm "), (" h de media; ", " h de mitjana; "), (" % de noches < 6 h. ", " % de nits < 6 h. "), ("Cansancio al día siguiente: ", "Cansament l'endemà: "),
    (" tras dormir poco frente a ", " després de dormir poc davant de "), (" tras dormir bien.", " després de dormir bé."), (" €/mes. Por categoría: ", " €/mes. Per categoria: "),
    ("Desencadenantes: ", "Desencadenants: "), ("Cuestionarios: ", "Qüestionaris: "), ("muy fluctuante", "molt fluctuant"), ("bastante estable", "força estable"), ("sin datos", "sense dades"), ("aún no hay", "encara no n'hi ha"),
    (" aún no tiene registros suficientes en este periodo.", " encara no té prou registres en aquest període."),
    ("); va ", "); va "), ("Su disparador principal es «", "El seu desencadenant principal és «"), (" puntos de cansancio).", " punts de cansament)."), ("Sensible al calor: +", "Sensible a la calor: +"),
    (" puntos con > 28 °C o salto > 6 °C. Revisar climatización y horarios.", " punts amb > 28 °C o salt > 6 °C. Revisar climatització i horaris."), ("Duerme menos de 6 h el ", "Dorm menys de 6 h el "),
    (" % de las noches.", " % de les nits."), ("Gasto de bolsillo ~", "Despesa de butxaca ~"), (" €/mes (rango SEN): valorar trabajo social.", " €/mes (rang SEN): valorar treball social."),
    ("Solo registra el ", "Només registra el "), (" % de los días: datos menos fiables.", " % dels dies: dades menys fiables."),
    ("Cuando duermes menos de 6 horas, al día siguiente tienes ", "Quan dorms menys de 6 hores, l'endemà tens "),
    ("Con calor o con un cambio brusco de temperatura, tienes ", "Amb calor o amb un canvi brusc de temperatura, tens "),
    ("Después de un día de mucho estrés, tienes ", "Després d'un dia de molt d'estrès, tens "), ("Si un día te mueves mucho más de lo normal, al día siguiente lo notas ", "Si un dia et mous molt més del normal, l'endemà ho notes "),
    ("Los días con síntomas tienes ", "Els dies amb símptomes tens "), (" más cansancio.", " més cansament."), ("mucho más", "molt més"), ("bastante más", "força més"), ("un poco más", "una mica més"),
    ("No hay ningún paciente con ese correo. Pídele que se registre primero en Kairos.", "No hi ha cap pacient amb aquest correu. Demana-li que es registri primer a Kairos."),
    (" ya está en tu panel.", " ja és al teu tauler."), (" añadido a tu panel.", " afegit al teu tauler."), ("No se ha podido añadir. Inténtalo otra vez.", "No s'ha pogut afegir. Torna-ho a provar."),
    ("No hay ninguna cuenta de familiar con ese correo. Pídele que se registre en Kairos como «Familiar».", "No hi ha cap compte de familiar amb aquest correu. Demana-li que es registri a Kairos com a «Familiar»."),
    (" ya está en tu lista.", " ja és a la teva llista."), ("Ya tienes una pareja en tu lista. Si ha cambiado, quítala primero.", "Ja tens una parella a la teva llista. Si ha canviat, treu-la primer."),
    (" ya puede ver lo que compartes.", " ja pot veure el que comparteixes."), ("No se ha podido añadir.", "No s'ha pogut afegir."),
    ("Cuenta de ", "Compte de "), (" creada. Inicia sesión.", " creat. Inicia la sessió."), ("No se ha podido cargar esta sección: ", "No s'ha pogut carregar aquesta secció: "),
    ("hace ", "fa "), (" días", " dies"), (" día", " dia"),
    ("Nota guardada.", "Nota desada."), ("cansancio ", "cansament "), (" · aviso de riesgo alto", " · avís de risc alt"), ("sin registro", "sense registre"),
    # Fechas
    ("lunes", "dilluns"), ("martes", "dimarts"), ("miércoles", "dimecres"), ("jueves", "dijous"), ("viernes", "divendres"), ("sábado", "dissabte"), ("domingo", "diumenge"),
    ("enero", "gener"), ("febrero", "febrer"), ("marzo", "març"), ("abril", "abril"), ("mayo", "maig"), ("junio", "juny"), ("julio", "juliol"),
    ("agosto", "agost"), ("septiembre", "setembre"), ("octubre", "octubre"), ("noviembre", "novembre"), ("diciembre", "desembre"),
]
FRAG.sort(key=lambda p: -len(p[0]))


def t(texto):  # type: ignore[no-untyped-def]
    """Devuelve el texto en catalán. Si no es un str, lo deja igual."""
    if not isinstance(texto, str) or not texto:
        return texto
    if texto in CA:
        return CA[texto]
    out = texto
    for es, ca in FRAG:
        if es in out:
            out = out.replace(es, ca)
    for es, ca in CA.items():  # frases completas que aparecen dentro de otras (p. ej. «Riesgo alto» en un chip compuesto)
        if len(es) > 12 and es in out:
            out = out.replace(es, ca)
    return out


def _parchear(cls, posicional: str | None, claves: tuple[str, ...]) -> None:  # type: ignore[no-untyped-def]
    original = cls.__init__
    if getattr(original, "_ca", False):
        return

    def init(self, *args, **kwargs):  # type: ignore[no-untyped-def]
        if posicional and args and isinstance(args[0], str):
            args = (t(args[0]),) + tuple(args[1:])
        for k in claves:
            if isinstance(kwargs.get(k), str):
                kwargs[k] = t(kwargs[k])
        original(self, *args, **kwargs)

    init._ca = True  # type: ignore[attr-defined]
    cls.__init__ = init


def activar() -> None:
    """Parchea los controles de Flet para que todo lo que se pinta salga en catalán."""
    _parchear(ft.Text, "value", ("value", "tooltip"))
    for c in [getattr(ft, n) for n in ("Button", "TextButton", "OutlinedButton", "FilledButton", "ElevatedButton") if hasattr(ft, n)]:
        _parchear(c, "content", ("content", "text", "tooltip"))
    _parchear(ft.IconButton, None, ("tooltip",))
    _parchear(ft.TextField, None, ("label", "hint_text", "helper_text", "tooltip"))
    _parchear(ft.Dropdown, None, ("label", "hint_text", "tooltip"))
    _parchear(ft.Checkbox, "label", ("label", "tooltip"))
    _parchear(ft.Switch, None, ("label", "tooltip"))
    _parchear(ft.Container, None, ("tooltip",))

    # Opciones de desplegable: si solo tienen clave, mostrar la clave traducida (la clave guardada no cambia)
    opt = ft.dropdown.Option
    original = opt.__init__
    if not getattr(original, "_ca", False):
        def init_opt(self, key=None, text=None, *args, **kwargs):  # type: ignore[no-untyped-def]
            if text is None and isinstance(key, str):
                text = t(key)
            elif isinstance(text, str):
                text = t(text)
            original(self, key, text, *args, **kwargs)
        init_opt._ca = True  # type: ignore[attr-defined]
        opt.__init__ = init_opt
