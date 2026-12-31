"""Fuente de data/lecciones.json (Italian Trainer). Edita aquí y ejecuta:

    python scripts/lecciones_it.py          # escribe data/lecciones.json y valida el grafo

Cada lección es una ciudad del viaje: "lat"/"lon" la sitúan en el mapa y "etiqueta" dice dónde va su nombre
(n, s, e, o, ne, no, se, so). "requiere" son las lecciones que hay que superar antes (todas). Formato de los
ejercicios en assets/leccion.js. El texto de "explicacion" y "cultura" es HTML propio (no viene del usuario).
"""
import json
from pathlib import Path

L = []

L.append(dict(
    id='ciao', lugar='Roma', lat=41.90, lon=12.50, etiqueta='o', requiere=[],
    titulo='Ciao, Roma: saludar y presentarse',
    resumen='Empieza el viaje en la capital: saluda, preséntate y pregunta cómo está alguien.',
    objetivos=['Saludar y despedirte según la hora y la confianza.', 'Decir cómo te llamas y de dónde eres.',
               'Distinguir el trato de «tu» y de «Lei».'],
    vocabulario=[
        dict(t='Ciao', es='Hola / adiós', nota='Solo con confianza: amigos, familia, gente joven.'),
        dict(t='Buongiorno', es='Buenos días', nota='Hasta media tarde; vale también como «buenas tardes».'),
        dict(t='Buonasera', es='Buenas tardes / buenas noches (al llegar)'),
        dict(t='Buonanotte', es='Buenas noches (al irse a dormir)'),
        dict(t='Arrivederci', es='Adiós (formal o neutro)'),
        dict(t='A presto', es='Hasta pronto'),
        dict(t='Grazie', es='Gracias'),
        dict(t='Prego', es='De nada / adelante / ¿perdón?'),
        dict(t='Per favore', es='Por favor'),
        dict(t='Scusi', es='Perdone (formal)'),
        dict(t='Piacere', es='Encantado / encantada'),
    ],
    explicacion=[
        dict(titulo='Presentarse', html='<p>Para decir tu nombre se usa el verbo <em>chiamarsi</em>: <strong lang="it">Mi chiamo Ana</strong> (me llamo Ana). Para preguntar: <strong lang="it">Come ti chiami?</strong> (tú) o <strong lang="it">Come si chiama?</strong> (usted).</p><p>El origen: <strong lang="it">Sono spagnolo / spagnola</strong> (soy español / española), <strong lang="it">Sono di Madrid</strong> (soy de Madrid).</p>'),
        dict(titulo='«Tu» y «Lei»', html='<p>En italiano el trato formal se hace con <strong lang="it">Lei</strong> (literalmente «ella»), con el verbo en tercera persona, igual que nuestro «usted»: <span lang="it">Come sta?</span> (¿cómo está usted?) frente a <span lang="it">Come stai?</span> (¿cómo estás?). Se usa con desconocidos, en tiendas y con gente mayor.</p>'),
    ],
    frases=[dict(t='Come stai?', es='¿Cómo estás?'), dict(t='Sto bene, grazie. E tu?', es='Estoy bien, gracias. ¿Y tú?'),
            dict(t='Mi chiamo Luca. E tu, come ti chiami?', es='Me llamo Luca. ¿Y tú, cómo te llamas?'),
            dict(t='Piacere di conoscerti!', es='¡Encantado de conocerte!'), dict(t='Sono di Siviglia.', es='Soy de Sevilla.')],
    cultura=dict(titulo='Curiosidad de Roma', html='<p>En Roma oirás mucho <span lang="it">«Ciao, bella!»</span> entre amigas, pero en una tienda lo normal es entrar con <span lang="it">«Buongiorno!»</span> y salir con <span lang="it">«Arrivederci!»</span>. Saludar al entrar es casi obligatorio.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Entras en una farmacia a las 10 de la mañana. ¿Qué dices?', opciones=['Ciao!', 'Buongiorno!', 'Buonanotte!', 'Prego!'], correcta=1, explicacion='En una tienda y con desconocidos, «Buongiorno» es lo adecuado por la mañana.'),
        dict(tipo='elige', pregunta='¿Qué significa «Piacere»?', opciones=['Por favor', 'Encantado', 'Perdone', 'De nada'], correcta=1, explicacion='«Piacere» se dice al conocer a alguien. «Por favor» es «per favore».'),
        dict(tipo='escribe', pregunta='Escribe en italiano: «Me llamo Marta».', respuestas=['Mi chiamo Marta'], explicacion='Mi chiamo + nombre.'),
        dict(tipo='elige', pregunta='¿Cómo preguntas «¿cómo está usted?»', opciones=['Come stai?', 'Come sta?', 'Come ti chiami?', 'Come stanno?'], correcta=1, explicacion='Con «Lei» el verbo va en tercera persona: «Come sta?».'),
        dict(tipo='ordena', pregunta='Ordena: «Soy de Valencia».', palabras=['Sono', 'di', 'Valencia.'], explicacion='«Sono di» + ciudad.'),
        dict(tipo='escucha', texto='Arrivederci, a presto!', opciones=['¡Adiós, hasta pronto!', '¡Buenas noches, que descanses!', '¡Gracias, de nada!', '¡Hola, encantado!'], correcta=0, explicacion='«Arrivederci» es adiós y «a presto», hasta pronto.'),
        dict(tipo='escribe', pregunta='Te dan las gracias. Contesta «de nada» en italiano.', respuestas=['Prego'], explicacion='«Prego» es la respuesta a «grazie».'),
        dict(tipo='elige', pregunta='Te vas a dormir. ¿Cómo te despides?', opciones=['Buonasera', 'Buongiorno', 'Buonanotte', 'Piacere'], correcta=2, explicacion='«Buonanotte» es para despedirse antes de dormir; «buonasera» es un saludo de tarde.'),
    ],
))

L.append(dict(
    id='pronuncia', lugar='Napoli', lat=40.85, lon=14.27, etiqueta='e', requiere=['ciao'],
    titulo='Napoli: cómo suena el italiano',
    resumen='En la ciudad de la pizza aprendes a leer en voz alta: c, g, sc, gn, gl y las consonantes dobles.',
    objetivos=['Leer bien c y g delante de cada vocal.', 'Pronunciar gn, gl y sc.', 'Notar las consonantes dobles.'],
    vocabulario=[
        dict(t='ciao', es='hola', nota='ci + vocal suena «ch»: «chao».'), dict(t='che', es='que', nota='ch suena «k»: «ke».'),
        dict(t='gelato', es='helado', nota='ge suena «ye» suave, como en inglés «gem».'), dict(t='spaghetti', es='espaguetis', nota='gh suena «g» dura.'),
        dict(t='gnocchi', es='ñoquis', nota='gn suena como nuestra «ñ».'), dict(t='famiglia', es='familia', nota='gli suena parecido a «lli» de «calle» en algunas zonas: «famiLLa».'),
        dict(t='pesce', es='pescado', nota='sce / sci suena «she»: «peshe».'), dict(t='scuola', es='escuela', nota='scu suena «sku».'),
        dict(t='pizza', es='pizza', nota='zz suena «ts» fuerte.'), dict(t='caffè', es='café', nota='La doble ff se alarga.'),
        dict(t='casa', es='casa', nota='En el norte la s entre vocales suena más sonora (como una z inglesa).'),
    ],
    explicacion=[
        dict(titulo='C y G: duras o suaves', html='<ul><li><strong>ca, co, cu, chi, che</strong> → «ka, ko, ku, ki, ke»: <span lang="it">casa, chiave</span>.</li><li><strong>ce, ci</strong> → «che, chi»: <span lang="it">cena, cinema</span>.</li><li><strong>ga, go, gu, ghi, ghe</strong> → «ga, go, gu, gui, gue»: <span lang="it">gatto, spaghetti</span>.</li><li><strong>ge, gi</strong> → como la «j» inglesa de «jam»: <span lang="it">gelato, giorno</span>.</li></ul><p>Es al revés que en español: en italiano la <strong>h</strong> después de c o g sirve para endurecer el sonido.</p>'),
        dict(titulo='Consonantes dobles', html='<p>Las dobles se pronuncian más largas y cambian el significado: <span lang="it">pala</span> (pala) / <span lang="it">palla</span> (pelota), <span lang="it">caro</span> (caro) / <span lang="it">carro</span> (carro), <span lang="it">nono</span> (noveno) / <span lang="it">nonno</span> (abuelo).</p>'),
    ],
    frases=[dict(t='Una pizza margherita, per favore.', es='Una pizza margarita, por favor.'), dict(t='Ciao, nonno!', es='¡Hola, abuelo!'),
            dict(t='Che bella giornata!', es='¡Qué día tan bonito!')],
    cultura=dict(titulo='Curiosidad de Nápoles', html='<p>La pizza margherita lleva los colores de la bandera: tomate, mozzarella y albahaca. Cuenta la tradición que se bautizó así en honor de la reina Margarita de Saboya, en 1889.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='¿Cómo suena «ch» en «chiesa» (iglesia)?', opciones=['Como «ch» de chocolate', 'Como «k»', 'Como «sh»', 'Como «ll»'], correcta=1, explicacion='En italiano ch + e/i suena «k»: «kiesa».'),
        dict(tipo='elige', pregunta='¿Qué palabra se pronuncia con el sonido de nuestra «ñ»?', opciones=['gnocchi', 'gelato', 'gatto', 'ghiaccio'], correcta=0, explicacion='gn suena «ñ»: «ñoki».'),
        dict(tipo='elige', pregunta='¿Cuál significa «abuelo»?', opciones=['nono', 'nonno', 'none', 'nonna'], correcta=1, explicacion='«nonno» lleva doble n; «nono» es noveno y «nonna», abuela.'),
        dict(tipo='escucha', texto='pesce', opciones=['pescado', 'melocotón', 'peso', 'paz'], correcta=0, explicacion='sce suena «she»: «peshe».'),
        dict(tipo='elige', pregunta='¿Cómo suena «ci» en «cinema»?', opciones=['«si»', '«ki»', '«chi»', '«ji»'], correcta=2, explicacion='c + i suena «chi».'),
        dict(tipo='escribe', pregunta='Escribe la palabra italiana para «helado».', respuestas=['gelato'], explicacion='Con ge: «gelato».'),
        dict(tipo='elige', pregunta='¿En qué palabra la g suena dura (como en «gato»)?', opciones=['giorno', 'gelato', 'spaghetti', 'gente'], correcta=2, explicacion='gh mantiene la g dura delante de e/i.'),
        dict(tipo='escucha', texto='Una pizza, per favore.', opciones=['Una pizza, por favor.', 'Una pizza para llevar.', 'Dos pizzas, gracias.', 'Una pizza grande.'], correcta=0),
    ],
))

L.append(dict(
    id='articoli', lugar='Perugia', lat=43.11, lon=12.39, etiqueta='e', requiere=['ciao'],
    titulo='Perugia: el género y los artículos',
    resumen='En la ciudad de los estudiantes extranjeros ordenas las palabras: masculino, femenino y sus artículos.',
    objetivos=['Reconocer el género por la terminación.', 'Elegir entre il, lo, l\', la, i, gli, le.', 'Usar un, uno, una, un\'.'],
    vocabulario=[
        dict(t='il libro', es='el libro'), dict(t='la casa', es='la casa'), dict(t='lo studente', es='el estudiante', nota='lo delante de s + consonante, z, gn, ps, y.'),
        dict(t="l'amico", es='el amigo', nota="l' delante de vocal."), dict(t='i libri', es='los libros'), dict(t='gli studenti', es='los estudiantes'),
        dict(t='le case', es='las casas'), dict(t='uno zaino', es='una mochila', nota='«zaino» es masculino.'), dict(t="un'amica", es='una amiga'),
        dict(t='il museo', es='el museo'), dict(t='la piazza', es='la plaza'),
    ],
    explicacion=[
        dict(titulo='Género', html='<p>Casi siempre: <strong>-o</strong> masculino (<span lang="it">il ragazzo</span>), <strong>-a</strong> femenino (<span lang="it">la ragazza</span>), <strong>-e</strong> puede ser los dos (<span lang="it">il fiore, la notte</span>). En plural: -o → <strong>-i</strong>, -a → <strong>-e</strong>, -e → <strong>-i</strong>.</p>'),
        dict(titulo='Artículos determinados', html='<table class="tabla-gramatica"><tr><th></th><th>Singular</th><th>Plural</th></tr><tr><td>Masc. (consonante)</td><td lang="it">il</td><td lang="it">i</td></tr><tr><td>Masc. (s+consonante, z, gn, ps, y)</td><td lang="it">lo</td><td lang="it">gli</td></tr><tr><td>Masc. (vocal)</td><td lang="it">l\'</td><td lang="it">gli</td></tr><tr><td>Fem. (consonante)</td><td lang="it">la</td><td lang="it">le</td></tr><tr><td>Fem. (vocal)</td><td lang="it">l\'</td><td lang="it">le</td></tr></table>'),
        dict(titulo='Artículos indeterminados', html='<p><span lang="it">un</span> (masc.), <span lang="it">uno</span> (masc. delante de s+consonante, z…), <span lang="it">una</span> (fem.), <span lang="it">un\'</span> (fem. delante de vocal): <span lang="it">un libro, uno zaino, una casa, un\'amica</span>.</p>'),
    ],
    frases=[dict(t='Il museo è bellissimo.', es='El museo es precioso.'), dict(t='Gli studenti sono in piazza.', es='Los estudiantes están en la plaza.')],
    cultura=dict(titulo='Curiosidad de Perugia', html='<p>Perugia es ciudad de estudiantes de todo el mundo: su Università per Stranieri enseña italiano a extranjeros desde 1925. Y es la cuna de los «Baci», los bombones que llevan dentro un mensaje de amor.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='___ studente', opciones=['il', 'lo', 'la', "l'"], correcta=1, explicacion='s + consonante → lo.'),
        dict(tipo='elige', pregunta='___ amica (singular)', opciones=['la', "l'", 'lo', 'una'], correcta=1, explicacion="Femenino delante de vocal → l'."),
        dict(tipo='elige', pregunta='El plural de «lo zaino» es…', opciones=['i zaini', 'gli zaini', 'le zaine', 'lo zaini'], correcta=1, explicacion='lo → gli.'),
        dict(tipo='escribe', pregunta='Escribe el plural de «la casa».', respuestas=['le case'], explicacion='la → le, -a → -e.'),
        dict(tipo='elige', pregunta='___ libri', opciones=['gli', 'le', 'i', 'il'], correcta=2, explicacion='il → i.'),
        dict(tipo='elige', pregunta='Artículo indeterminado: ___ zaino', opciones=['un', 'uno', 'una', "un'"], correcta=1, explicacion='z → uno.'),
        dict(tipo='ordena', pregunta='Ordena: «Los estudiantes están en la plaza».', palabras=['Gli', 'studenti', 'sono', 'in', 'piazza.'], explicacion='«Gli studenti» y «in piazza» (sin artículo, como «in casa»).'),
        dict(tipo='escribe', pregunta='Escribe en italiano «el museo».', respuestas=['il museo'], explicacion='Masculino con consonante → il.'),
    ],
))

L.append(dict(
    id='tavola', lugar='Palermo', lat=38.12, lon=13.36, etiqueta='n', requiere=['pronuncia', 'numeri'],
    titulo='Palermo: a la mesa',
    resumen='En la capital de la comida callejera juntas pronunciación y números para pedir y pagar en una trattoria.',
    objetivos=['Pedir comida y bebida con «vorrei».', 'Pedir la cuenta.', 'Entender un menú sencillo.'],
    vocabulario=[
        dict(t='il menù', es='la carta'), dict(t='il primo', es='el primer plato (pasta, arroz, sopa)'), dict(t='il secondo', es='el segundo plato (carne o pescado)'),
        dict(t='il contorno', es='la guarnición'), dict(t='il dolce', es='el postre'), dict(t="l'acqua frizzante", es='el agua con gas'),
        dict(t="l'acqua naturale", es='el agua sin gas'), dict(t='il vino rosso', es='el vino tinto'), dict(t='il conto', es='la cuenta'),
        dict(t='buono', es='bueno, rico'), dict(t='il cameriere', es='el camarero'),
    ],
    explicacion=[
        dict(titulo='«Vorrei» para pedir', html='<p><strong lang="it">Vorrei</strong> (querría) es la forma educada de pedir: <span lang="it">Vorrei un caffè</span>. También se usa <span lang="it">Per me…</span> (para mí…) y <span lang="it">Prendo…</span> (tomo…).</p>'),
        dict(titulo='Cómo se organiza una comida', html='<p>El orden clásico es <em>antipasto</em> → <em>primo</em> → <em>secondo</em> con <em>contorno</em> → <em>dolce</em> → <em>caffè</em>. Nadie pide todo: lo normal es un primo o un secondo.</p>'),
    ],
    frases=[dict(t='Vorrei un piatto di tagliatelle, per favore.', es='Querría un plato de tallarines, por favor.'), dict(t='Il conto, per favore.', es='La cuenta, por favor.'),
            dict(t="Un'acqua naturale, grazie.", es='Un agua sin gas, gracias.'), dict(t='È tutto buonissimo!', es='¡Está todo riquísimo!')],
    cultura=dict(titulo='Curiosidad de Palermo', html='<p>En Palermo se come por la calle: <em>arancine</em> (bolas de arroz fritas), <em>panelle</em> y <em>cannoli</em>. Y una pista de género: en Palermo se dice <span lang="it">l\'arancina</span> (femenino) y en Catania <span lang="it">l\'arancino</span>. Ah, y el capuchino se toma por la mañana, nunca después de comer.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='¿Cómo pides educadamente un café?', opciones=['Voglio caffè!', 'Vorrei un caffè, per favore.', 'Dammi il caffè.', 'Caffè, prego.'], correcta=1, explicacion='«Vorrei» + artículo + cosa + «per favore».'),
        dict(tipo='elige', pregunta='¿Qué es «il conto»?', opciones=['El cuento', 'La cuenta', 'El camarero', 'El postre'], correcta=1),
        dict(tipo='escribe', pregunta='Pide la cuenta: «La cuenta, por favor».', respuestas=['Il conto, per favore', 'Il conto per favore'], explicacion='«Il conto» es masculino.'),
        dict(tipo='elige', pregunta='Un plato de pasta en un menú italiano es…', opciones=['un secondo', 'un contorno', 'un primo', 'un dolce'], correcta=2),
        dict(tipo='escucha', texto="Vorrei un'acqua frizzante.", opciones=['Querría un agua con gas.', 'Querría un agua sin gas.', 'Querría un vino tinto.', 'Querría un zumo frío.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Querría un plato de tallarines».', palabras=['Vorrei', 'un', 'piatto', 'di', 'tagliatelle.'], explicacion='«un piatto di» + comida.'),
        dict(tipo='elige', pregunta='«Il dolce» es…', opciones=['el postre', 'el aceite', 'el pan', 'el dulce de leche'], correcta=0),
        dict(tipo='escribe', pregunta='Escribe «el vino tinto» en italiano.', respuestas=['il vino rosso'], explicacion='Tinto es «rosso» (rojo).'),
    ],
))

L.append(dict(
    id='essere-avere', lugar='Firenze', lat=43.77, lon=11.25, etiqueta='o', requiere=['articoli'],
    titulo='Firenze: essere y avere',
    resumen='En la cuna del Renacimiento aprendes los dos verbos que lo sostienen todo: ser/estar y tener.',
    objetivos=['Conjugar essere y avere en presente.', 'Usar c\'è y ci sono.', 'Decir la edad con avere.'],
    vocabulario=[
        dict(t='io sono', es='yo soy / estoy'), dict(t='tu sei', es='tú eres / estás'), dict(t='lui / lei è', es='él / ella es / está'),
        dict(t='noi siamo', es='nosotros somos'), dict(t='voi siete', es='vosotros sois'), dict(t='loro sono', es='ellos son'),
        dict(t='io ho', es='yo tengo', nota='La h no suena: «o».'), dict(t='tu hai', es='tú tienes'), dict(t='lui / lei ha', es='él / ella tiene'),
        dict(t='noi abbiamo', es='nosotros tenemos'), dict(t='voi avete', es='vosotros tenéis'), dict(t='loro hanno', es='ellos tienen'),
    ],
    explicacion=[
        dict(titulo='Essere: ser y estar a la vez', html='<p>El italiano no distingue ser y estar: <span lang="it">Sono stanco</span> (estoy cansado), <span lang="it">Sono italiano</span> (soy italiano). Para la salud se usa <em>stare</em>: <span lang="it">Sto bene</span>.</p>'),
        dict(titulo='La edad se «tiene»', html='<p>Como en español: <span lang="it">Ho trent\'anni</span> (tengo treinta años). Pero el hambre, la sed o el frío también: <span lang="it">Ho fame, ho sete, ho freddo</span>.</p>'),
        dict(titulo="C'è / ci sono", html="<p>Equivalen a «hay»: <span lang=\"it\">C'è una torre</span> (hay una torre), <span lang=\"it\">Ci sono molti turisti</span> (hay muchos turistas). En italiano cambia según singular o plural.</p>"),
    ],
    frases=[dict(t='Il Duomo è bellissimo.', es='La catedral es preciosa.'), dict(t='Ho fame!', es='¡Tengo hambre!'),
            dict(t='Ci sono molti turisti oggi.', es='Hoy hay muchos turistas.'), dict(t='Quanti anni hai?', es='¿Cuántos años tienes?')],
    ejercicios=[
        dict(tipo='elige', pregunta='Noi ___ in Italia.', opciones=['sono', 'siamo', 'siete', 'è'], correcta=1),
        dict(tipo='elige', pregunta='Loro ___ due figli.', opciones=['hanno', 'ha', 'avete', 'abbiamo'], correcta=0),
        dict(tipo='escribe', pregunta='Escribe «tengo hambre» en italiano.', respuestas=['ho fame', 'io ho fame'], explicacion='El hambre se «tiene»: ho fame.'),
        dict(tipo='elige', pregunta='___ molti turisti.', opciones=["C'è", 'Ci sono', 'Sono', 'Hanno'], correcta=1, explicacion='Plural → ci sono.'),
        dict(tipo='elige', pregunta='¿Cómo se dice «estás cansado»?', opciones=['Sei stanco.', 'Hai stanco.', 'Stai stanco.', 'È stanco.'], correcta=0, explicacion='Con essere: «sei stanco».'),
        dict(tipo='escucha', texto='Quanti anni hai?', opciones=['¿Cuántos años tienes?', '¿Cuánto cuesta?', '¿Cuántos hijos tienes?', '¿Qué hora es?'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Él tiene treinta años y está en Florencia».', palabras=['Lui', 'ha', "trent'anni", 'ed', 'è', 'a', 'Firenze.'], explicacion="La edad con avere; «ed» es «e» delante de vocal."),
        dict(tipo='escribe', pregunta='Completa con avere: «Voi ___ sete?»', respuestas=['avete'], explicacion='voi avete.'),
    ],
))

def voz(t):
    """Texto en italiano con su botón 🔊 para el HTML de una explicación (mismo marcado que CursoVoz.boton)."""
    return (f'<span lang="it">{t}</span><button class="btn-voz" type="button" data-decir="{t}" '
            f'aria-label="Escuchar: {t}" title="Escuchar">🔊</button>')


def nota(t):
    return f'<span class="voc-nota">{t}</span>'


def tabla(cabecera, filas):
    return ('<div class="tabla-scroll"><table class="tabla-gramatica"><thead><tr>'
            + ''.join(f'<th>{c}</th>' for c in cabecera) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '</tbody></table></div>')


# <numeri-tabla>, <numeri-maquina> y <numeri-practica> son las piezas interactivas de assets/numeri.js.
L.append(dict(
    id='numeri', lugar='Bari', lat=41.12, lon=16.87, etiqueta='n', requiere=['pronuncia'],
    titulo='Bari: números y precios',
    resumen='En el puerto de los ferris hacia Grecia aprendes las 31 piezas y las cuatro reglas con las que se forma cualquier número, y preguntas cuánto cuesta.',
    objetivos=['Formar y entender cualquier número, del 0 a los millones, a partir de 31 piezas.',
               'Reconocer los patrones: -dici, las decenas, la vocal que cae y -tré.',
               'Preguntar y entender precios, también con céntimos.'],
    vocabulario=[
        dict(t='zero, uno, due, tre', es='0, 1, 2, 3'), dict(t='quattro, cinque, sei', es='4, 5, 6'), dict(t='sette, otto, nove, dieci', es='7, 8, 9, 10'),
        dict(t='undici, dodici, tredici', es='11, 12, 13'), dict(t='quattordici, quindici, sedici', es='14, 15, 16'),
        dict(t='diciassette, diciotto', es='17, 18'), dict(t='diciannove', es='19'),
        dict(t='venti, trenta, quaranta', es='20, 30, 40'), dict(t='cinquanta, sessanta', es='50, 60'), dict(t='settanta, ottanta, novanta', es='70, 80, 90'),
        dict(t='cento', es='cien, ciento', nota='Siempre igual: no hay diferencia entre «cien» y «ciento».'),
        dict(t='mille, duemila', es='mil, dos mil', nota='mille solo para 1000; desde 2000, -mila.'),
        dict(t='un milione, due milioni', es='un millón, dos millones'),
        dict(t='Quanto costa?', es='¿Cuánto cuesta?'), dict(t='Quanto costano?', es='¿Cuánto cuestan?'),
        dict(t='euro', es='euro, euros', nota='No cambia en plural: dieci euro.'), dict(t='centesimi', es='céntimos'),
    ],
    explicacion=[
        dict(titulo='31 piezas para todos los números', html='<p>No hay que memorizar cien números, sino <strong>31 piezas</strong>: del 0 al 19 (20 piezas), las decenas del 20 al 90 (8), <span lang="it">cento</span>, <span lang="it">mille</span> y <span lang="it">milione</span>. Con ellas y cuatro reglas llegas hasta 999.999.999:</p><ol><li><strong>Se pegan de mayor a menor, sin «y»</strong>: treinta y cinco → <span lang="it">trentacinque</span>.</li><li><strong>Con 1 y 8, la decena pierde su vocal</strong>: <span lang="it">venti + uno → ventuno</span>, <span lang="it">venti + otto → ventotto</span>.</li><li><strong>El 3 al final lleva tilde</strong>: <span lang="it">tre</span>, pero <span lang="it">ventitré, centotré</span>.</li><li><strong><span lang="it">mille</span> cambia a <span lang="it">-mila</span></strong> desde 2000: <span lang="it">mille, duemila, tremila</span>.</li></ol>'),
        dict(titulo='Del 11 al 19: ¿«dici» detrás o delante?', html='<p><span lang="it">-dici</span> es «diez». Del 11 al 16 va <strong>detrás</strong>; del 17 al 19 pasa <strong>delante</strong>. En español el cambio llega antes, en el 16 (quince → <strong>dieci</strong>séis); en italiano, en el 17.</p>'
             + tabla(['Detrás (11–16)', 'Delante (17–19)'], [
                 ['11 ' + voz('undici'), '17 ' + voz('diciassette')], ['12 ' + voz('dodici'), '18 ' + voz('diciotto')],
                 ['13 ' + voz('tredici'), '19 ' + voz('diciannove')], ['14 ' + voz('quattordici'), ''], ['15 ' + voz('quindici'), ''], ['16 ' + voz('sedici'), '']])
             + '<p>Del 11 al 16 la fuerza cae justo antes de <span lang="it">-dici</span>: <span lang="it"><strong>un</strong>dici, <strong>do</strong>dici, <strong>se</strong>dici</span>. Fíjate en las dobles: <span lang="it">dicia<strong>ss</strong>ette, dicia<strong>nn</strong>ove</span>.</p>'),
        dict(titulo='Las decenas: unidad + -anta', html='<p>Desde el 40, todas acaban en <span lang="it">-anta</span> y se parecen a su unidad. Solo <span lang="it">venti</span> y <span lang="it">trenta</span> van por libre.</p>'
             + tabla(['Unidad', 'Decena'], [
                 ['2 <span lang="it">due</span>', '20 ' + voz('venti')], ['3 <span lang="it">tre</span>', '30 ' + voz('trenta')],
                 ['4 <span lang="it">quattro</span>', '40 ' + voz('quaranta')], ['5 <span lang="it">cinque</span>', '50 ' + voz('cinquanta')],
                 ['6 <span lang="it"><strong>s</strong>ei</span>', '60 ' + voz('sessanta')], ['7 <span lang="it">se<strong>tt</strong>e</span>', '70 ' + voz('settanta')],
                 ['8 <span lang="it">otto</span>', '80 ' + voz('ottanta')], ['9 <span lang="it">nove</span>', '90 ' + voz('novanta')]])
             + '<p>Las que más se confunden de oído son 60 y 70: <span lang="it">se<strong>ss</strong>anta</span> suena con s, como <span lang="it">sei</span>; <span lang="it">se<strong>tt</strong>anta</span>, con t, como <span lang="it">sette</span>.</p>'),
        dict(titulo='El mapa del 0 al 99', html='<p>Toca un número para oírlo y ver cómo se forma, o un patrón para resaltarlo. Cada fila repite lo mismo: decena, vocal que cae en el 1 y el 8, tilde en el 3, y el resto solo se pega.</p><numeri-tabla></numeri-tabla>'),
        dict(titulo='Cientos, miles y millones', html=tabla(['Cifra', 'Italiano y qué pasa'], [
                 ['100', voz('cento') + nota('Sin «un» delante.')], ['200', voz('duecento') + nota('Unidad + cento. No cambia nunca: ni plural ni femenino.')],
                 ['101', voz('centouno') + nota('cento no pierde la vocal con uno.')], ['108', voz('centootto') + nota('Tampoco con otto, aunque también verás «centotto».')],
                 ['180', voz('centottanta') + nota('Con ottanta sí la pierde.')],
                 ['1.000', voz('mille') + nota('Sin «un» delante.')], ['2.000', voz('duemila') + nota('mille → -mila.')],
                 ['23.000', voz('ventitremila') + nota('Aquí tre no va al final: sin tilde.')],
                 ['1.000.000', voz('un milione') + nota('Con «un» y separado.')], ['2.500.000', voz('due milioni cinquecentomila') + nota('milioni va suelto; el resto, junto.')]])
             + '<p>Los años se leen como cualquier número, igual que en español: 1998 es ' + voz('millenovecentonovantotto') + ' y 2027 es ' + voz('duemilaventisette') + '.</p>'),
        dict(titulo='La máquina de números', html='<p>Escribe el número que quieras y mira de qué piezas está hecho. Cada color es un tipo de pieza.</p><numeri-maquina></numeri-maquina>'),
        dict(titulo='Precios', html='<p><span lang="it">Quanto costa il biglietto?</span> → <span lang="it">Costa venti euro.</span> Si preguntas por varias cosas: <span lang="it">Quanto costano le cartoline?</span></p><p>«Euro» no cambia en plural. Los céntimos van detrás de «e», y la palabra <span lang="it">centesimi</span> casi siempre se calla: 3,50 € es ' + voz('tre euro e cinquanta') + '. Sin euros sí se dice: 0,80 € es ' + voz('ottanta centesimi') + '.</p>'),
        dict(titulo='Practica sin fin', html='<p>Números al azar para coger soltura. No cuenta para superar la lección ni se guarda.</p><numeri-practica></numeri-practica>'),
    ],
    frases=[dict(t='Quanto costa il traghetto per la Grecia?', es='¿Cuánto cuesta el ferri a Grecia?'), dict(t='Sono ottanta euro.', es='Son ochenta euros.'),
            dict(t='Costa dodici euro e cinquanta.', es='Cuesta doce euros con cincuenta.'), dict(t='Il treno parte dal binario diciassette.', es='El tren sale de la vía diecisiete.'),
            dict(t='È troppo caro!', es='¡Es demasiado caro!')],
    cultura=dict(titulo='Curiosidad de Bari', html='<p>En el casco antiguo de Bari las señoras hacen <em>orecchiette</em> a mano en la calle, delante de su casa, y las venden al peso: ¡buen sitio para practicar los números!</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='¿Cómo se dice 28?', opciones=['ventiotto', 'ventotto', 'vent\'otto', 'venti otto'], correcta=1, explicacion='venti pierde la i delante de otto.'),
        dict(tipo='escribe', pregunta='Escribe en letras el número 17.', respuestas=['diciassette'], explicacion='Desde el 17, dici- va delante; y con doble s: diciassette.'),
        dict(tipo='elige', pregunta='¿Cómo se dice 16?', opciones=['diciassei', 'sedici', 'seidici', 'dicisei'], correcta=1, explicacion='Hasta el 16, -dici va detrás: sedici.'),
        dict(tipo='escucha', texto='Costa sessanta euro.', opciones=['Cuesta 60 euros.', 'Cuesta 70 euros.', 'Cuesta 16 euros.', 'Cuesta 600 euros.'], correcta=0, explicacion='sessanta, con s como sei. 70 es settanta.'),
        dict(tipo='escribe', pregunta='Escribe en letras el número 21.', respuestas=['ventuno'], explicacion='venti + uno → ventuno.'),
        dict(tipo='elige', pregunta='¿Cuál está bien escrito?', opciones=['trentatre', 'trentatré', 'trenta e tre', 'trentré'], correcta=1, explicacion='Todo junto, sin «y», y con tilde: tre al final de un compuesto es -tré.'),
        dict(tipo='elige', pregunta='¿Qué número es «centottantuno»?', opciones=['108', '118', '181', '801'], correcta=2, explicacion='cento + ottanta + uno: 181.'),
        dict(tipo='escribe', pregunta='Escribe en letras el número 3000.', respuestas=['tremila'], explicacion='mille pasa a -mila: tremila.'),
        dict(tipo='escucha', texto='Millenovecentonovantotto.', pregunta='¿Qué año has oído?', opciones=['1988', '1998', '1997', '1898'], correcta=1, explicacion='mille + nove + cento + novanta + otto: 1998.'),
        dict(tipo='elige', pregunta='¿Cuánto cuestan (plural) las postales?', opciones=['Quanto costa le cartoline?', 'Quanto costano le cartoline?', 'Quanti costa le cartoline?', 'Che costa le cartoline?'], correcta=1, explicacion='Varias cosas: costano.'),
        dict(tipo='elige', pregunta='¿Cómo se dice 3,50 €?', opciones=['tre euri e cinquanta', 'tre euro e cinquanta', 'tre euro e quindici', 'trecinquanta euri'], correcta=1, explicacion='euro no cambia en plural; los céntimos, detrás de «e».'),
        dict(tipo='ordena', pregunta='Ordena: «¿Cuánto cuesta el billete?»', palabras=['Quanto', 'costa', 'il', 'biglietto?']),
    ],
))

L.append(dict(
    id='verbi-are', lugar='Bologna', lat=44.49, lon=11.34, etiqueta='n', requiere=['essere-avere'],
    titulo='Bologna: los verbos en -are',
    resumen='En «la dotta», la ciudad de la universidad más antigua, conjugas los verbos más comunes: parlare, lavorare, abitare.',
    objetivos=['Conjugar en presente los verbos regulares en -are.', 'Hablar de tu trabajo y de dónde vives.'],
    vocabulario=[
        dict(t='parlare', es='hablar'), dict(t='lavorare', es='trabajar'), dict(t='abitare', es='vivir (residir)'), dict(t='studiare', es='estudiar'),
        dict(t='mangiare', es='comer'), dict(t='comprare', es='comprar'), dict(t='aspettare', es='esperar'), dict(t='guardare', es='mirar', nota='¡Falso amigo! No es «guardar».'),
        dict(t="l'ufficio", es='la oficina'), dict(t='il negozio', es='la tienda'),
    ],
    explicacion=[
        dict(titulo='Presente de -are', html='<p><span lang="it">parlare</span>: io parl<strong>o</strong>, tu parl<strong>i</strong>, lui/lei parl<strong>a</strong>, noi parl<strong>iamo</strong>, voi parl<strong>ate</strong>, loro parl<strong>ano</strong>. Ojo al acento en <em>loro</em>: <span lang="it">PARlano</span>, no «parLAno».</p>'),
        dict(titulo='Verbos en -care, -gare, -iare', html='<p><span lang="it">cercare</span> añade h para no perder el sonido duro: <span lang="it">tu cerchi, noi cerchiamo</span>. <span lang="it">mangiare, studiare</span> no duplican la i: <span lang="it">tu mangi, tu studi</span>.</p>'),
    ],
    frases=[dict(t='Lavoro in un ufficio in centro.', es='Trabajo en una oficina en el centro.'), dict(t='Abito a Bologna da due anni.', es='Vivo en Bolonia desde hace dos años.'),
            dict(t='Parli italiano?', es='¿Hablas italiano?')],
    cultura=dict(titulo='Curiosidad de Bolonia', html='<p>La Universidad de Bolonia, fundada en 1088, es la más antigua del mundo occidental. Y en Bolonia no existen los «espaguetis a la boloñesa»: allí el <em>ragù</em> se come con <span lang="it">tagliatelle</span>.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Noi ___ italiano.', opciones=['parlo', 'parliamo', 'parlano', 'parlate'], correcta=1),
        dict(tipo='escribe', pregunta='Conjuga: «tu (lavorare)».', respuestas=['lavori', 'tu lavori'], explicacion='tu → -i: lavori.'),
        dict(tipo='elige', pregunta='¿Qué significa «guardare»?', opciones=['guardar', 'mirar', 'esperar', 'vigilar a un niño'], correcta=1, explicacion='Falso amigo: «guardare la TV» es ver la tele. «Guardar» se dice «conservare» o «mettere via».'),
        dict(tipo='elige', pregunta='Loro ___ a Roma.', opciones=['abita', 'abitano', 'abitate', 'abitiamo'], correcta=1),
        dict(tipo='escribe', pregunta='Conjuga: «tu (mangiare)».', respuestas=['mangi', 'tu mangi'], explicacion='No se duplica la i: mangi.'),
        dict(tipo='ordena', pregunta='Ordena: «Vivo en Bolonia».', palabras=['Abito', 'a', 'Bologna.'], explicacion='Con ciudades se usa «a».'),
        dict(tipo='escucha', texto='Parli italiano?', opciones=['¿Hablas italiano?', '¿Eres italiano?', '¿Estudias italiano?', '¿Vives en Italia?'], correcta=0),
        dict(tipo='elige', pregunta='Tu ___ un lavoro (buscar).', opciones=['cerci', 'cerchi', 'cerca', 'cercate'], correcta=1, explicacion='Se añade h: cerchi.'),
    ],
))

L.append(dict(
    id='verbi-ere-ire', lugar='Milano', lat=45.46, lon=9.19, etiqueta='n', requiere=['verbi-are'],
    titulo='Milano: los verbos en -ere y en -ire',
    resumen='En la ciudad del trabajo y la moda completas el presente: prendere, dormire y los verbos con -isc-.',
    objetivos=['Conjugar verbos en -ere y en -ire.', 'Reconocer los verbos que añaden -isc-.'],
    vocabulario=[
        dict(t='prendere', es='coger, tomar'), dict(t='leggere', es='leer'), dict(t='scrivere', es='escribir'), dict(t='vedere', es='ver'),
        dict(t='dormire', es='dormir'), dict(t='partire', es='salir (de viaje)'), dict(t='aprire', es='abrir'), dict(t='finire', es='terminar'),
        dict(t='capire', es='entender'), dict(t='preferire', es='preferir'),
    ],
    explicacion=[
        dict(titulo='-ere', html='<p><span lang="it">prendere</span>: prend<strong>o</strong>, prend<strong>i</strong>, prend<strong>e</strong>, prend<strong>iamo</strong>, prend<strong>ete</strong>, prend<strong>ono</strong>.</p>'),
        dict(titulo='-ire, dos modelos', html='<p><span lang="it">dormire</span>: dorm<strong>o</strong>, dorm<strong>i</strong>, dorm<strong>e</strong>, dorm<strong>iamo</strong>, dorm<strong>ite</strong>, dorm<strong>ono</strong>.</p><p>Muchos verbos en -ire añaden <strong>-isc-</strong> en todas las personas salvo noi y voi: <span lang="it">capire → capisco, capisci, capisce, capiamo, capite, capiscono</span>. Igual: <span lang="it">finire, preferire, pulire</span>.</p>'),
    ],
    frases=[dict(t='Non capisco, può ripetere?', es='No entiendo, ¿puede repetir?'), dict(t='Prendo il treno delle otto.', es='Cojo el tren de las ocho.'),
            dict(t='Preferisco il caffè.', es='Prefiero el café.')],
    cultura=dict(titulo='Curiosidad de Milán', html='<p>A la hora del <em>aperitivo</em> (de 18 a 20 h), en Milán se pide una bebida y llega comida para picar incluida. Es casi un ritual al salir del trabajo.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Io non ___ (capire).', opciones=['capo', 'capisco', 'capiscio', 'capiamo'], correcta=1),
        dict(tipo='elige', pregunta='Voi ___ il giornale (leggere).', opciones=['leggete', 'leggite', 'leggono', 'leggi'], correcta=0),
        dict(tipo='escribe', pregunta='Conjuga: «loro (dormire)».', respuestas=['dormono', 'loro dormono'], explicacion='-ire → loro -ono.'),
        dict(tipo='escribe', pregunta='Conjuga: «lei (preferire)».', respuestas=['preferisce', 'lei preferisce'], explicacion='Verbo con -isc-: preferisce.'),
        dict(tipo='escucha', texto='Non capisco, può ripetere?', opciones=['No entiendo, ¿puede repetir?', 'No puedo, ¿lo repite?', 'No lo sé, ¿puede esperar?', 'No hablo, ¿puede escribir?'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Cojo el tren».', palabras=['Prendo', 'il', 'treno.']),
        dict(tipo='elige', pregunta='Noi ___ domani (partire).', opciones=['partono', 'partiamo', 'partiscono', 'partite'], correcta=1, explicacion='partire no lleva -isc-, y con noi nunca hay -isc-.'),
        dict(tipo='elige', pregunta='Tu ___ una lettera (scrivere).', opciones=['scrivo', 'scrivi', 'scrive', 'scrivete'], correcta=1),
    ],
))

L.append(dict(
    id='direzioni', lugar='Ancona', lat=43.62, lon=13.52, etiqueta='e', requiere=['essere-avere', 'numeri'],
    titulo='Ancona: pedir indicaciones',
    resumen='Bajas del ferri en el puerto de Ancona y te pierdes: pregunta dónde está algo y entiende la respuesta.',
    objetivos=['Preguntar dónde está un lugar.', 'Entender a destra, a sinistra, dritto.', 'Decir si algo está cerca o lejos.'],
    vocabulario=[
        dict(t="Dov'è…?", es='¿Dónde está…?'), dict(t='a destra', es='a la derecha'), dict(t='a sinistra', es='a la izquierda', nota='¡No «izquierda» sino «sinistra»!'),
        dict(t='sempre dritto', es='todo recto'), dict(t='vicino', es='cerca'), dict(t='lontano', es='lejos'), dict(t="all'angolo", es='en la esquina'),
        dict(t='la stazione', es='la estación'), dict(t='il porto', es='el puerto'), dict(t='la via', es='la calle'), dict(t='girare', es='girar'),
    ],
    explicacion=[
        dict(titulo='Preguntar con cortesía', html='<p><span lang="it">Scusi, dov\'è la stazione?</span> — <span lang="it">Scusi, c\'è una farmacia qui vicino?</span> Con desconocidos se usa <em>Lei</em>: <span lang="it">Mi può aiutare?</span> (¿me puede ayudar?).</p>'),
        dict(titulo='Las indicaciones', html='<p><span lang="it">Vada sempre dritto, poi giri a destra</span>: «siga todo recto y luego gire a la derecha». <em>Vada</em> y <em>giri</em> son el imperativo de cortesía (Lei); con un amigo dirás <span lang="it">vai</span> y <span lang="it">gira</span>.</p>'),
    ],
    frases=[dict(t="Scusi, dov'è il porto?", es='Perdone, ¿dónde está el puerto?'), dict(t='È lontano?', es='¿Está lejos?'),
            dict(t='No, è a cinque minuti a piedi.', es='No, está a cinco minutos a pie.'), dict(t='La seconda strada a sinistra.', es='La segunda calle a la izquierda.')],
    cultura=dict(titulo='Curiosidad de Ancona', html='<p>Ancona se asoma al Adriático desde un promontorio en forma de codo (su nombre viene del griego <em>ankón</em>, «codo»). Por esa forma se dice que desde allí se ve el sol salir y ponerse sobre el mar.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='«a sinistra» significa…', opciones=['a la derecha', 'a la izquierda', 'todo recto', 'detrás'], correcta=1),
        dict(tipo='escribe', pregunta='Pregunta «¿Dónde está la estación?»', respuestas=["Dov'è la stazione?", "Dov'è la stazione", 'Dove è la stazione?'], explicacion="«Dove è» se contrae en «dov'è»."),
        dict(tipo='escucha', texto='Vada sempre dritto, poi giri a destra.', opciones=['Siga todo recto y luego gire a la derecha.', 'Gire a la izquierda y siga recto.', 'Vuelva atrás y gire a la derecha.', 'Está a la derecha, muy cerca.'], correcta=0),
        dict(tipo='elige', pregunta='Lo contrario de «vicino» es…', opciones=['dritto', 'lontano', 'destra', 'angolo'], correcta=1),
        dict(tipo='ordena', pregunta='Ordena: «Perdone, ¿hay una farmacia cerca?»', palabras=['Scusi,', "c'è", 'una', 'farmacia', 'qui', 'vicino?']),
        dict(tipo='elige', pregunta='«all\'angolo» es…', opciones=['en el ángulo muerto', 'en la esquina', 'en el ángel', 'al final'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «todo recto» en italiano.', respuestas=['sempre dritto', 'dritto'], explicacion='«Sempre dritto».'),
        dict(tipo='elige', pregunta='¿Cómo preguntas si está lejos?', opciones=['È lontano?', 'È lungo?', 'È largo?', 'È tardi?'], correcta=0),
    ],
))

L.append(dict(
    id='famiglia', lugar='Genova', lat=44.41, lon=8.93, etiqueta='s', requiere=['verbi-are'],
    titulo='Genova: la familia y los posesivos',
    resumen='En la ciudad de los caruggi hablas de tu familia con mio, tuo, suo… y sus artículos.',
    objetivos=['Nombrar a la familia.', 'Usar los posesivos con y sin artículo.'],
    vocabulario=[
        dict(t='il padre', es='el padre'), dict(t='la madre', es='la madre'), dict(t='il fratello', es='el hermano'), dict(t='la sorella', es='la hermana'),
        dict(t='i genitori', es='los padres', nota='«I parenti» son los parientes, no los padres.'), dict(t='il figlio / la figlia', es='el hijo / la hija'),
        dict(t='il marito / la moglie', es='el marido / la mujer'), dict(t='lo zio / la zia', es='el tío / la tía'), dict(t='il nonno / la nonna', es='el abuelo / la abuela'),
        dict(t='il ragazzo / la ragazza', es='el chico / la chica; también novio / novia'),
    ],
    explicacion=[
        dict(titulo='El posesivo lleva artículo', html='<p>A diferencia del español, el posesivo va con artículo: <span lang="it">la mia casa</span> (mi casa), <span lang="it">il tuo libro</span> (tu libro), <span lang="it">i nostri amici</span> (nuestros amigos).</p>'),
        dict(titulo='Excepción: la familia en singular', html='<p>Con un familiar en singular y sin adjetivo, el artículo desaparece: <span lang="it">mio padre, tua sorella, suo marito</span>. Vuelve en plural (<span lang="it">i miei fratelli</span>), con diminutivos (<span lang="it">la mia sorellina</span>) y con <em>loro</em> (<span lang="it">il loro figlio</span>).</p>'),
    ],
    frases=[dict(t='Mia sorella abita a Genova.', es='Mi hermana vive en Génova.'), dict(t='I miei genitori sono in pensione.', es='Mis padres están jubilados.'),
            dict(t='Hai fratelli?', es='¿Tienes hermanos?')],
    cultura=dict(titulo='Curiosidad de Génova', html='<p>Los <em>caruggi</em> son las callejuelas estrechísimas del centro histórico de Génova, uno de los más grandes de Europa. Y de aquí viene el pesto: <em>pesto alla genovese</em>, la receta de la nonna en muchas familias.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='«Mi padre» en italiano:', opciones=['il mio padre', 'mio padre', 'la mia padre', 'mi padre'], correcta=1, explicacion='Familiar en singular: sin artículo.'),
        dict(tipo='elige', pregunta='«Mis hermanos»:', opciones=['miei fratelli', 'i miei fratelli', 'le mie fratelli', 'i mii fratelli'], correcta=1, explicacion='En plural vuelve el artículo.'),
        dict(tipo='elige', pregunta='¿Qué significa «i genitori»?', opciones=['los parientes', 'los padres', 'los generales', 'los abuelos'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «mi casa» en italiano.', respuestas=['la mia casa'], explicacion='Posesivo con artículo: la mia casa.'),
        dict(tipo='elige', pregunta='«Su hijo» (de ellos):', opciones=['loro figlio', 'il loro figlio', 'suo figlio', 'il suo figlio'], correcta=1, explicacion='«loro» siempre lleva artículo.'),
        dict(tipo='escucha', texto='Mia sorella abita a Genova.', opciones=['Mi hermana vive en Génova.', 'Mi madre trabaja en Génova.', 'Mi tía vive en Génova.', 'Mi hermana viene de Génova.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Mis padres están jubilados».', palabras=['I', 'miei', 'genitori', 'sono', 'in', 'pensione.']),
        dict(tipo='escribe', pregunta='Escribe «la hermana» en italiano.', respuestas=['la sorella'], explicacion='«sorella».'),
    ],
))

L.append(dict(
    id='orario', lugar='Matera', lat=40.67, lon=16.60, etiqueta='so', requiere=['numeri'],
    titulo='Matera: la hora y los días',
    resumen='Entre las casas cueva de los Sassi preguntas la hora, quedas un día de la semana y entiendes horarios.',
    objetivos=['Preguntar y decir la hora.', 'Nombrar los días de la semana.', 'Quedar: «a che ora?».'],
    vocabulario=[
        dict(t='Che ore sono?', es='¿Qué hora es?'), dict(t="È l'una.", es='Es la una.'), dict(t='Sono le tre.', es='Son las tres.'),
        dict(t='e mezza', es='y media'), dict(t='e un quarto', es='y cuarto'), dict(t='meno un quarto', es='menos cuarto'),
        dict(t='lunedì, martedì, mercoledì', es='lunes, martes, miércoles'), dict(t='giovedì, venerdì', es='jueves, viernes'),
        dict(t='sabato, domenica', es='sábado, domingo'), dict(t='oggi, domani, ieri', es='hoy, mañana, ayer'), dict(t='mezzogiorno / mezzanotte', es='mediodía / medianoche'),
    ],
    explicacion=[
        dict(titulo='Decir la hora', html='<p><span lang="it">È l\'una</span> (singular), pero <span lang="it">Sono le due, sono le tre…</span> Minutos: <span lang="it">Sono le quattro e dieci</span>, <span lang="it">Sono le cinque meno venti</span>. Para quedar: <span lang="it">A che ora?</span> → <span lang="it">Alle otto</span> (a las ocho).</p>'),
        dict(titulo='Los días', html='<p>Los días van en minúscula y son masculinos salvo <span lang="it">la domenica</span>. «El lunes» (habitual) es <span lang="it">il lunedì</span>; «este lunes», simplemente <span lang="it">lunedì</span>.</p>'),
    ],
    frases=[dict(t='Scusi, che ore sono?', es='Perdone, ¿qué hora es?'), dict(t='Ci vediamo sabato alle nove.', es='Nos vemos el sábado a las nueve.'),
            dict(t='Il museo è chiuso il lunedì.', es='El museo cierra los lunes.')],
    cultura=dict(titulo='Curiosidad de Matera', html='<p>Los <em>Sassi</em> de Matera son barrios excavados en la roca, habitados desde la prehistoria. En los años cincuenta se desalojaron por insalubres; hoy son Patrimonio de la Humanidad y Matera fue Capital Europea de la Cultura en 2019.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='¿Cómo se dice «es la una»?', opciones=["Sono l'una.", "È l'una.", 'È le una.', 'Sono la una.'], correcta=1, explicacion='La una es singular: è l\'una.'),
        dict(tipo='escucha', texto='Sono le sette e mezza.', opciones=['Son las siete y media.', 'Son las seis y media.', 'Son las siete y cuarto.', 'Son las siete menos cuarto.'], correcta=0),
        dict(tipo='escribe', pregunta='Escribe «domingo» en italiano.', respuestas=['domenica', 'la domenica'], explicacion='«domenica», femenino.'),
        dict(tipo='elige', pregunta='«Ci vediamo domani» significa…', opciones=['Nos vemos mañana', 'Nos vimos ayer', 'Nos vemos hoy', 'Nos vemos el domingo'], correcta=0),
        dict(tipo='elige', pregunta='«A las ocho» se dice…', opciones=['Alle otto', 'A le otto', 'Le otto', 'In otto'], correcta=0, explicacion='a + le = alle.'),
        dict(tipo='ordena', pregunta='Ordena: «¿Qué hora es?»', palabras=['Che', 'ore', 'sono?'], explicacion='Literalmente «¿qué horas son?».'),
        dict(tipo='elige', pregunta='¿Qué día va después de «mercoledì»?', opciones=['martedì', 'giovedì', 'venerdì', 'lunedì'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «ayer» en italiano.', respuestas=['ieri'], explicacion='oggi, domani, ieri.'),
    ],
))

L.append(dict(
    id='falsi-amici', lugar='Catania', lat=37.50, lon=15.09, etiqueta='e', requiere=['tavola', 'orario'],
    titulo='Catania: cuidado con los falsos amigos',
    resumen='En el mercado de la Pescheria descubres las palabras que se parecen al español pero significan otra cosa.',
    objetivos=['Reconocer los falsos amigos más frecuentes.', 'Evitar los malentendidos clásicos de un hispanohablante.'],
    vocabulario=[
        dict(t='il burro', es='la mantequilla', nota='¡No es un burro! (asino)'), dict(t='salire', es='subir', nota='Salir es «uscire».'),
        dict(t='caldo', es='caliente, calor', nota='El caldo es «brodo».'), dict(t='la camera', es='la habitación', nota='La cámara de fotos es «macchina fotografica».'),
        dict(t='subito', es='enseguida', nota='Súbito, de repente, es «improvvisamente».'), dict(t='aceto', es='vinagre', nota='El aceite es «olio».'),
        dict(t='imbarazzata', es='avergonzada', nota='Embarazada es «incinta».'), dict(t='la tazza', es='la taza'), dict(t='il negozio', es='la tienda', nota='El negocio es «l\'affare».'),
        dict(t='la gamba', es='la pierna', nota='La gamba es «gambero».'), dict(t='lo stipendio', es='el sueldo'),
    ],
    explicacion=[
        dict(titulo='Por qué hay tantos', html='<p>Italiano y español comparten casi todo el vocabulario latino, y por eso nos entendemos tan bien… hasta que una palabra ha cambiado de significado en una de las dos lenguas. Fíjate sobre todo en la comida, el cuerpo y los verbos de movimiento.</p>'),
        dict(titulo='Una frase peligrosa', html='<p>Si dices <span lang="it">«Sono imbarazzata»</span> no anuncias un bebé: dices que te da vergüenza. Para lo otro: <span lang="it">«Sono incinta»</span>.</p>'),
    ],
    frases=[dict(t='Vorrei pane e burro.', es='Querría pan con mantequilla.'), dict(t='Saliamo in camera.', es='Subimos a la habitación.'),
            dict(t='Arrivo subito!', es='¡Voy enseguida!'), dict(t='Che caldo oggi!', es='¡Qué calor hace hoy!')],
    cultura=dict(titulo='Curiosidad de Catania', html='<p>Catania vive a los pies del Etna, el volcán activo más alto de Europa, y se reconstruyó con su piedra negra tras el terremoto de 1693. Sicilia fue árabe durante dos siglos: muchas palabras sicilianas vienen del árabe, igual que tantas españolas.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='En un bar pides «pane e burro». ¿Qué te traen?', opciones=['Pan con mantequilla', 'Pan con un burro', 'Pan con aceite', 'Pan con miel'], correcta=0),
        dict(tipo='elige', pregunta='«Salire» significa…', opciones=['salir', 'subir', 'saltar', 'saludar'], correcta=1),
        dict(tipo='escribe', pregunta='¿Cómo se dice «embarazada» en italiano?', respuestas=['incinta'], explicacion='«imbarazzata» es avergonzada.'),
        dict(tipo='elige', pregunta='«La camera» es…', opciones=['la cámara de fotos', 'la habitación', 'la camarera', 'la cama'], correcta=1),
        dict(tipo='elige', pregunta='«Arrivo subito» significa…', opciones=['Llego de repente', 'Llego enseguida', 'Llego tarde', 'Subo ahora'], correcta=1),
        dict(tipo='escucha', texto='Che caldo oggi!', opciones=['¡Qué calor hace hoy!', '¡Qué caldo tan rico!', '¡Qué frío hace hoy!', '¡Qué tarde es hoy!'], correcta=0),
        dict(tipo='elige', pregunta='Quieres aliñar la ensalada con aceite. Pides…', opciones=['aceto', 'olio', 'burro', 'brodo'], correcta=1, explicacion='Aceite = olio; aceto es vinagre.'),
        dict(tipo='escribe', pregunta='¿Cómo se dice «salir» en italiano? (infinitivo)', respuestas=['uscire'], explicacion='Salir = uscire; salire = subir.'),
    ],
))

L.append(dict(
    id='preposizioni', lugar='Venezia', lat=45.44, lon=12.33, etiqueta='e', requiere=['direzioni', 'verbi-ere-ire'],
    titulo='Venezia: las preposiciones articuladas',
    resumen='Entre canales y puentes aprendes a unir preposición y artículo: del, al, nel, sul…',
    objetivos=['Formar las preposiciones articuladas.', 'Elegir entre a, in, da, di, su.'],
    vocabulario=[
        dict(t='del, della, dei', es='del, de la, de los'), dict(t='al, alla, ai', es='al, a la, a los'), dict(t='dal, dalla', es='desde el / la; en casa de'),
        dict(t='nel, nella, nei', es='en el, en la, en los'), dict(t='sul, sulla', es='sobre el / la'), dict(t='in centro', es='en el centro'),
        dict(t='a casa', es='en / a casa'), dict(t='dal medico', es='al / en el médico'), dict(t='il ponte', es='el puente'),
    ],
    explicacion=[
        dict(titulo='Preposición + artículo = una palabra', html='<table class="tabla-gramatica"><tr><th></th><th>il</th><th>la</th><th>lo</th><th>i</th><th>le</th></tr><tr><td>di</td><td lang="it">del</td><td lang="it">della</td><td lang="it">dello</td><td lang="it">dei</td><td lang="it">delle</td></tr><tr><td>a</td><td lang="it">al</td><td lang="it">alla</td><td lang="it">allo</td><td lang="it">ai</td><td lang="it">alle</td></tr><tr><td>da</td><td lang="it">dal</td><td lang="it">dalla</td><td lang="it">dallo</td><td lang="it">dai</td><td lang="it">dalle</td></tr><tr><td>in</td><td lang="it">nel</td><td lang="it">nella</td><td lang="it">nello</td><td lang="it">nei</td><td lang="it">nelle</td></tr><tr><td>su</td><td lang="it">sul</td><td lang="it">sulla</td><td lang="it">sullo</td><td lang="it">sui</td><td lang="it">sulle</td></tr></table>'),
        dict(titulo='¿a, in o da?', html='<ul><li><strong>a</strong> + ciudad: <span lang="it">abito a Venezia</span>.</li><li><strong>in</strong> + país, región o lugares «sin artículo»: <span lang="it">in Italia, in Toscana, in centro, in banca</span>.</li><li><strong>da</strong> + persona = a casa de / a la consulta de: <span lang="it">vado da Marco, dal dentista</span>.</li></ul>'),
    ],
    frases=[dict(t='Il vaporetto passa sul Canal Grande.', es='El vaporetto pasa por el Gran Canal.'), dict(t='Vado dal medico alle dieci.', es='Voy al médico a las diez.'),
            dict(t='Il libro è sul tavolo.', es='El libro está sobre la mesa.')],
    cultura=dict(titulo='Curiosidad de Venecia', html='<p>Venecia se asienta sobre 118 islas unidas por más de 400 puentes. El <em>vaporetto</em> es su autobús: barcos que recorren el Gran Canal. Allí no se va «a pie por la calle» sino <span lang="it">lungo il canale</span>.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Il libro è ___ tavolo (sobre la mesa).', opciones=['sul', 'nel', 'al', 'del'], correcta=0),
        dict(tipo='elige', pregunta='Vado ___ dentista.', opciones=['al', 'dal', 'nel', 'in'], correcta=1, explicacion='Con personas, «da»: dal dentista.'),
        dict(tipo='escribe', pregunta='di + la = ?', respuestas=['della'], explicacion='di + la → della.'),
        dict(tipo='elige', pregunta='Abito ___ Italia.', opciones=['a', 'in', 'da', 'nella'], correcta=1, explicacion='Países con «in», sin artículo.'),
        dict(tipo='elige', pregunta='Abito ___ Venezia.', opciones=['in', 'a', 'da', 'su'], correcta=1, explicacion='Ciudades con «a».'),
        dict(tipo='escribe', pregunta='in + i = ?', respuestas=['nei'], explicacion='in + i → nei.'),
        dict(tipo='ordena', pregunta='Ordena: «Las llaves están en el bolso».', palabras=['Le', 'chiavi', 'sono', 'nella', 'borsa.']),
        dict(tipo='escucha', texto='Ci vediamo alle cinque in piazza.', opciones=['Nos vemos a las cinco en la plaza.', 'Nos vemos a las cinco en el palacio.', 'Nos vimos a las cinco en la plaza.', 'Nos vemos en cinco minutos en casa.'], correcta=0),
    ],
))

L.append(dict(
    id='passato', lugar='Torino', lat=45.07, lon=7.69, etiqueta='o', requiere=['verbi-ere-ire', 'famiglia'],
    titulo='Torino: contar lo que hiciste',
    resumen='Última parada del primer viaje: el passato prossimo para contar qué hiciste ayer o el fin de semana.',
    objetivos=['Formar el passato prossimo con avere y con essere.', 'Hacer concordar el participio con essere.'],
    vocabulario=[
        dict(t='ho mangiato', es='he comido / comí'), dict(t='ho visto', es='he visto / vi', nota='Participio irregular de vedere.'),
        dict(t='ho fatto', es='he hecho / hice'), dict(t='ho preso', es='he cogido / cogí'), dict(t='sono andato / andata', es='he ido / fui'),
        dict(t='sono arrivato / arrivata', es='he llegado / llegué'), dict(t='sono stato / stata', es='he estado / estuve'), dict(t='ieri sera', es='anoche'),
        dict(t='la settimana scorsa', es='la semana pasada'), dict(t='il fine settimana', es='el fin de semana'),
    ],
    explicacion=[
        dict(titulo='Avere o essere', html='<p>El passato prossimo es <em>auxiliar + participio</em> y se usa también donde en España diríamos «comí, fui». La mayoría de verbos van con <strong>avere</strong> (<span lang="it">ho mangiato</span>); los de movimiento y cambio de estado van con <strong>essere</strong> (<span lang="it">sono andato, sono nato, sono rimasto</span>).</p>'),
        dict(titulo='Concordancia con essere', html='<p>Con essere el participio concuerda con el sujeto como un adjetivo: <span lang="it">Marco è andato</span>, <span lang="it">Giulia è andata</span>, <span lang="it">loro sono andati</span>, <span lang="it">le ragazze sono andate</span>.</p>'),
    ],
    frases=[dict(t='Ieri sera ho mangiato una pizza.', es='Anoche comí una pizza.'), dict(t='Siamo andati a Torino in treno.', es='Fuimos a Turín en tren.'),
            dict(t='Sei mai stata in Italia?', es='¿Has estado alguna vez en Italia?')],
    cultura=dict(titulo='Curiosidad de Turín', html='<p>Turín fue la primera capital del Reino de Italia (1861). Allí nació el <em>bicerin</em>, una bebida de café, chocolate y nata servida en vaso, y allí se fundó Fiat en 1899.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Ieri io ___ al cinema.', opciones=['ho andato', 'sono andato', 'sono andare', 'ho andata'], correcta=1, explicacion='andare va con essere.'),
        dict(tipo='elige', pregunta='Noi ___ una pizza.', opciones=['abbiamo mangiato', 'siamo mangiati', 'abbiamo mangiati', 'siamo mangiato'], correcta=0),
        dict(tipo='escribe', pregunta='Participio de «vedere»:', respuestas=['visto'], explicacion='vedere → visto.'),
        dict(tipo='elige', pregunta='Giulia è ___ ieri.', opciones=['arrivato', 'arrivata', 'arrivati', 'arrivate'], correcta=1, explicacion='Con essere concuerda: arrivata.'),
        dict(tipo='escucha', texto='Il fine settimana siamo stati a Roma.', opciones=['El fin de semana estuvimos en Roma.', 'El fin de semana vamos a Roma.', 'La semana pasada fuimos a Roma.', 'Este fin de semana estamos en Roma.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Anoche comí una pizza».', palabras=['Ieri', 'sera', 'ho', 'mangiato', 'una', 'pizza.']),
        dict(tipo='escribe', pregunta='Escribe «he hecho» en italiano.', respuestas=['ho fatto'], explicacion='fare → fatto.'),
        dict(tipo='elige', pregunta='Le ragazze sono ___ a casa (quedarse: rimanere).', opciones=['rimasto', 'rimaste', 'rimasti', 'rimasta'], correcta=1, explicacion='Femenino plural: rimaste.'),
    ],
))


def validar(lecciones):
    ids = [l['id'] for l in lecciones]
    assert len(ids) == len(set(ids)), 'ids repetidos'
    vistos = set()
    for l in lecciones:
        for r in l['requiere']:
            assert r in vistos, f"{l['id']}: requiere {r}, que tiene que ir antes en la lista"
        vistos.add(l['id'])
        assert l['etiqueta'] in ('n', 's', 'e', 'o', 'ne', 'no', 'se', 'so'), l['id']
        for i, e in enumerate(l['ejercicios']):
            donde = f"{l['id']} ejercicio {i + 1}"
            assert e['tipo'] in ('elige', 'escribe', 'ordena', 'escucha'), donde
            if e['tipo'] in ('elige', 'escucha'):
                assert 0 <= e['correcta'] < len(e['opciones']), donde
                assert len(set(e['opciones'])) == len(e['opciones']), donde
            if e['tipo'] == 'escribe':
                assert e['respuestas'], donde
            if e['tipo'] == 'ordena':
                assert len(e['palabras']) >= 2, donde
        assert len(l['ejercicios']) >= 6, l['id']


# Orden del viaje (numeración de las paradas). Cada lección tiene que ir después de las que requiere.
ORDEN = ['ciao', 'pronuncia', 'articoli', 'numeri', 'essere-avere', 'tavola', 'orario', 'verbi-are', 'direzioni',
         'famiglia', 'verbi-ere-ire', 'falsi-amici', 'preposizioni', 'passato']
L.sort(key=lambda l: ORDEN.index(l['id']))

if __name__ == '__main__':
    validar(L)
    salida = Path(__file__).resolve().parent.parent / 'data' / 'lecciones.json'
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(json.dumps({'lecciones': L}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(L)} lecciones, {sum(len(l["ejercicios"]) for l in L)} ejercicios -> {salida}')
