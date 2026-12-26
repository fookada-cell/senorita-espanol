import json, os
R = "/home/user/senorita-espanol/content"
EP = f"{R}/sunday/ep12"; SP = f"{R}/spinoffs/semana-12"
os.makedirs(EP, exist_ok=True); os.makedirs(SP, exist_ok=True)

SCENES = [
("01", "Madrid, January: a new idea", [
 ("Hola, soy Mateo. Tengo cuarenta y cinco años y vivo en Madrid.", "Hi, I'm Mateo. I'm forty-five and I live in Madrid."),
 ("Desde que dejé mi trabajo de oficina, pruebo cosas nuevas cada mes.", "Since I left my office job, I've been trying new things every month."),
 ("Este invierno probé algo que nunca había hecho: esquiar.", "This winter I tried something I had never done: skiing."),
 ("Mi amigo Javier me dijo: «Tienes que ir a Sierra Nevada, en Granada. ¡Hay mucha nieve!».", "My friend Javier told me: \"You have to go to Sierra Nevada, in Granada. There's lots of snow!\""),
 ("Así que reservé un hotel para el último fin de semana de enero. Te cuento cómo fue.", "So I booked a hotel for the last weekend of January. Let me tell you how it went."),
]),
("02", "Up the mountain", [
 ("El viernes cogí el tren de Madrid a Granada. El viaje duró unas tres horas y media.", "On Friday I took the train from Madrid to Granada. The journey took about three and a half hours."),
 ("Desde Granada, un autobús subió a la montaña por una carretera con muchas curvas.", "From Granada, a bus went up the mountain on a road with lots of bends."),
 ("Mientras subíamos, la nieve aparecía por todas partes. Todo era blanco y brillante.", "As we went up, snow appeared everywhere. Everything was white and shining."),
 ("Cuando bajé del autobús, el aire estaba helado.", "When I got off the bus, the air was freezing."),
 ("Me puse el gorro y los guantes y dije: «¡Hace un frío que pela!».", "I put on my hat and gloves and said: \"It's freezing cold!\""),
]),
("03", "At the ski-rental shop", [
 ("El sábado por la mañana fui a una tienda de alquiler de esquís.", "On Saturday morning I went to a ski-rental shop."),
 ("Allí trabajaba Paco, un señor muy simpático con bigote. Me preguntó: «¿Qué número calza?».", "Paco worked there, a very friendly man with a moustache. He asked me: \"What shoe size do you take?\""),
 ("«Un cuarenta y tres», le contesté. Me dio unas botas enormes y muy duras.", "\"A forty-three,\" I answered. He gave me some enormous, very stiff boots."),
 ("«Me aprietan un poco», le dije. «Es normal. Las botas de esquí tienen que ir ajustadas», me explicó.", "\"They're a bit tight,\" I said. \"That's normal. Ski boots have to be tight,\" he explained."),
 ("También me alquiló unos esquís, unos bastones y un casco. Todo costó cuarenta euros por día.", "He also rented me some skis, some poles and a helmet. Everything cost forty euros a day."),
]),
("04", "The ski lesson", [
 ("A las diez empezó mi clase de esquí. Mi profesora se llamaba Lucía y era de Granada.", "At ten my ski lesson started. My instructor was called Lucía and she was from Granada."),
 ("En mi grupo había cinco niños de ocho años… y yo.", "In my group there were five eight-year-old children… and me."),
 ("Lucía nos explicó: «Doblad las rodillas y poned los esquís en forma de pizza».", "Lucía explained to us: \"Bend your knees and put your skis in a pizza shape.\""),
 ("Los niños lo hicieron perfecto a la primera. Yo, no tanto.", "The children did it perfectly the first time. Me, not so much."),
 ("Lucía se rio y me dijo: «Tranquilo, Mateo. Poco a poco».", "Lucía laughed and said to me: \"Relax, Mateo. Little by little.\""),
]),
("05", "The first fall", [
 ("Luego bajamos por una pista muy pequeña para principiantes.", "Then we went down a very small slope for beginners."),
 ("Al principio iba despacio y todo iba bien.", "At first I was going slowly and everything was going well."),
 ("Pero de repente, mis esquís se cruzaron y me caí delante de todos.", "But suddenly my skis crossed and I fell in front of everyone."),
 ("Un niño gritó: «¡Vaya tortazo!», y todos se rieron, ¡incluso yo!", "A child shouted: \"What a wipeout!\", and everyone laughed, even me!"),
 ("Tenía nieve en la cara, en el cuello y dentro de los guantes.", "I had snow on my face, on my neck and inside my gloves."),
]),
("06", "Trying again", [
 ("Levantarse con los esquís puestos es muy difícil. Lucía me ayudó y me dio un consejo.", "Getting up with your skis on is very difficult. Lucía helped me and gave me some advice."),
 ("«No mires los esquís. Mira hacia delante, adonde quieres ir».", "\"Don't look at your skis. Look ahead, where you want to go.\""),
 ("Lo intenté otra vez. Mientras bajaba, un niño pasó a mi lado muy rápido.", "I tried again. While I was going down, a child went past me very fast."),
 ("Me caí tres veces más esa mañana, pero cada vez me levantaba más rápido.", "I fell three more times that morning, but each time I got up faster."),
 ("A la una, comimos todos juntos en la cafetería de la estación.", "At one o'clock, we all had lunch together in the resort café."),
]),
("07", "At the first-aid post", [
 ("Por la tarde practiqué solo, pero en una caída me hice daño en la muñeca.", "In the afternoon I practised alone, but in one fall I hurt my wrist."),
 ("Fui al puesto de socorro, cerca de las pistas. Un enfermero me miró la mano.", "I went to the first-aid post, near the slopes. A nurse looked at my hand."),
 ("«¿Le duele si la muevo así?», me preguntó. «Un poco», le contesté.", "\"Does it hurt if I move it like this?\" he asked me. \"A little,\" I answered."),
 ("«No está rota. Póngase hielo esta noche y mañana estará mejor».", "\"It isn't broken. Put some ice on it tonight and tomorrow it will be better.\""),
 ("¡Qué alivio! No quería terminar mi aventura el primer día.", "What a relief! I didn't want to end my adventure on the first day."),
]),
("08", "Evening by the fire", [
 ("Por la noche, en el hotel, me senté junto a la chimenea con un chocolate caliente.", "In the evening, at the hotel, I sat by the fireplace with a hot chocolate."),
 ("Me dolían las piernas, los brazos y la muñeca. ¡Estaba hecho polvo!", "My legs, my arms and my wrist hurt. I was shattered!"),
 ("Lucía también estaba en el hotel con unos amigos y se acercó a mi mesa.", "Lucía was at the hotel too, with some friends, and she came over to my table."),
 ("«¿Qué tal la muñeca?», me preguntó. «Mejor, gracias. Pero estoy un poco desanimado», le dije.", "\"How's your wrist?\" she asked me. \"Better, thanks. But I'm a bit discouraged,\" I told her."),
 ("«Todo el mundo se cae al principio. Se aprende cayéndose», me contestó con una sonrisa.", "\"Everyone falls at the beginning. You learn by falling,\" she answered with a smile."),
]),
("09", "The chairlift", [
 ("El domingo por la mañana el cielo estaba completamente azul.", "On Sunday morning the sky was completely blue."),
 ("Lucía me dijo: «Hoy vamos a subir en el telesilla. Desde arriba se ve todo».", "Lucía told me: \"Today we're going to go up on the chairlift. From the top you can see everything.\""),
 ("Me daba un poco de miedo, porque no me gustan las alturas.", "I was a little scared, because I don't like heights."),
 ("Pero mientras subíamos, me olvidé del miedo. ¡Las vistas eran increíbles!", "But as we went up, I forgot about my fear. The views were incredible!"),
 ("A lo lejos se veían otras montañas y, muy al fondo, el mar Mediterráneo.", "In the distance you could see other mountains and, far away, the Mediterranean Sea."),
]),
("10", "The green run", [
 ("Arriba empezaba una pista verde, la más fácil de la estación.", "At the top there was a green run, the easiest one at the resort."),
 ("«Recuerda: rodillas dobladas y mira hacia delante», me dijo Lucía.", "\"Remember: knees bent and look ahead,\" Lucía told me."),
 ("Empecé a bajar despacio, haciendo curvas suaves.", "I started going down slowly, making gentle turns."),
 ("Esta vez no pensaba en caerme. Solo miraba la nieve, el sol y las montañas.", "This time I wasn't thinking about falling. I was just looking at the snow, the sun and the mountains."),
 ("¡Y bajé toda la pista sin caerme ni una vez!", "And I went down the whole run without falling even once!"),
]),
("11", "¡Enhorabuena, Mateo!", [
 ("Abajo, Lucía me esperaba aplaudiendo: «¡Enhorabuena, Mateo! ¡Ya sabes esquiar!».", "At the bottom, Lucía was waiting for me, clapping: \"Congratulations, Mateo! Now you can ski!\""),
 ("Los niños de mi grupo también estaban allí y gritaron: «¡Bravo, Mateo!».", "The children from my group were there too, and they shouted: \"Bravo, Mateo!\""),
 ("Me sentía cansado, pero muy orgulloso.", "I felt tired, but very proud."),
 ("Le di las gracias a Lucía y le pregunté: «¿Cuándo puedo probar una pista azul?».", "I thanked Lucía and asked her: \"When can I try a blue run?\""),
 ("«El año que viene», me contestó riéndose. «¡Pero solo si vuelves!».", "\"Next year,\" she answered, laughing. \"But only if you come back!\""),
]),
("12", "Free tapas in Granada", [
 ("Por la tarde le devolví los esquís a Paco y bajé a Granada en autobús.", "In the afternoon I gave the skis back to Paco and went down to Granada by bus."),
 ("Antes de coger el tren, fui a un bar cerca de la Alhambra.", "Before catching the train, I went to a bar near the Alhambra."),
 ("Pedí una caña y el camarero me puso una tapa gratis. ¡En Granada es una tradición!", "I ordered a small beer and the waiter gave me a free tapa. In Granada it's a tradition!"),
 ("Mientras comía, miré las fotos del fin de semana: nieve, sol y muchas caídas.", "While I was eating, I looked at the photos from the weekend: snow, sun and lots of falls."),
 ("Fue un fin de semana increíble. Y ya sé cuál es mi próximo plan: ¡volver a Sierra Nevada!", "It was an incredible weekend. And I already know what my next plan is: to go back to Sierra Nevada!"),
]),
]

L = {}
n = 0
for sid, title, rows in SCENES:
    assert len(rows) == 5, sid
    for es, en in rows:
        n += 1
        L[f"F{n:03d}"] = {"voice": "es", "text": es}
        L[f"M{n+10:03d}"] = {"voice": "en", "text": en}
assert n == 60
old = json.load(open(f"{R}/sunday/ep11/lines.json"))
host = {k: old[k] for k in ["M002", "M003", "M004", "M005", "M006", "M010"]}
host["M001"] = {"voice": "en", "text": "Welcome! Mateo is back, and this time he tries something he has never done: skiing! A snowy weekend in Sierra Nevada, in Granada. Three steps: listen with Spanish subtitles, then with the English translation, then at natural speed with no subtitles. Let's start!"}
host["M008"] = {"voice": "en", "text": "Thanks for listening. Tell me in the comments: have you ever skied? In winter, do you prefer the beach or the mountains?"}
host["M009"] = {"voice": "en", "text": "Subscribe, so you do not miss Mateo's next adventure."}
Q = [("¿Por qué fue Mateo a Sierra Nevada?", "Why did Mateo go to Sierra Nevada?"),
     ("¿Qué le pasó a Mateo en la muñeca, y qué le dijo el enfermero?", "What happened to Mateo's wrist, and what did the nurse tell him?"),
     ("¿Has esquiado alguna vez? En invierno, ¿prefieres la playa o la montaña?", "Have you ever skied? In winter, do you prefer the beach or the mountains?")]
S = [("¡Hace un frío que pela!", "\"Hace un frío que pela\" means \"It's freezing cold\". Literally, it's a cold that peels your skin. You hear it all winter in Spain, in Madrid and in the mountains.", 10),
     ("¡Vaya tortazo!", "\"Vaya tortazo\" means \"What a wipeout!\". A tortazo is a big slap, or a hard fall. People say it with a laugh when someone falls over.", 24),
     ("¡Estoy hecho polvo!", "\"Estoy hecho polvo\" means \"I'm shattered\", completely exhausted. Literally, \"I'm turned into dust\". A woman says \"estoy hecha polvo\".", 37)]
V = [("la nieve", "snow"), ("esquiar", "to ski"), ("alquilar", "to rent"), ("¿Qué número calza?", "What shoe size do you take? (formal)"),
     ("apretar", "to be too tight (shoes, boots)"), ("el casco", "the helmet"), ("los bastones", "the ski poles"), ("el principiante", "the beginner"),
     ("doblar las rodillas", "to bend your knees"), ("caerse", "to fall over"), ("hacerse daño", "to hurt yourself"), ("la muñeca", "the wrist"),
     ("el puesto de socorro", "the first-aid post"), ("el telesilla", "the chairlift"), ("dar miedo", "to scare, to be scary"), ("estar orgulloso", "to be proud")]
out = {}
for k, v in L.items(): out[k] = v
for k in ["M001", "M002", "M003", "M004", "M005", "M006", "M008", "M009", "M010"]: out[k] = host[k]
for i, (q, _) in enumerate(Q): out[f"Q{i+1}"] = {"voice": "es", "text": q}
for i, (s, e, x) in enumerate(S):
    out[f"S0{i+1}"] = {"voice": "es", "text": s}
    out[f"S0{i+1}e"] = {"voice": "en", "text": e}
    out[f"S0{i+1}x"] = {"voice": "es", "text": L[f"F{x:03d}"]["text"]}
out["F-GB"] = {"voice": "es", "text": "¡Hasta pronto!"}
for i, (v, e) in enumerate(V):
    out[f"V{i+1:02d}"] = {"voice": "es", "text": v}; out[f"V{i+1:02d}e"] = {"voice": "en", "text": e}
assert len(out) == 174, len(out)
json.dump(out, open(f"{EP}/lines.json", "w"), ensure_ascii=False, indent=1)

cfg = json.load(open(f"{R}/sunday/ep09/config.json"))
cfg["slug"] = "Senorita-SUNDAY-EP12-mi-primera-vez-en-la-nieve-full-video-subtitled-1080p-v3"
cfg["scenes"] = {f"{i+1:02d}": [i*5+1, i*5+5] for i in range(12)}
cfg["question_scene"] = "12"; cfg["slang_scenes"] = {"S01": "02", "S02": "05", "S03": "08"}
cfg["v3"] = True; cfg["listen3_tempo"] = 0.85
json.dump(cfg, open(f"{EP}/config.json", "w"), ensure_ascii=False, indent=1)

# ---------- story for approval ----------
md = ["# EP12 · Mi primera vez en la nieve (My First Time in the Snow) · Mateo · for approval\n",
"**Publishes:** Sun 31 Jan 2027 (story) · Mon 1 Feb 2027 (conversations) · **Level:** A2–B1 · **Voices:** El Faraon reads Mateo's Spanish, Cristina hosts in English (as in EP07–EP09).",
"**Characters:** Mateo (45, EP07–EP09) · Lucía, ski instructor from Granada (~30) · Paco, ski-rental shop (~55) · a first-aid nurse · a bar waiter in Granada",
"**Where:** Sierra Nevada ski resort (Granada), the last weekend of January 2027; the trip ends with free tapas in Granada.",
"**Grammar in this story:** the story is told in the past: **pretérito indefinido vs imperfecto** (*me caí / iba despacio, mientras bajaba…*) · *nunca había* + participle · **se impersonal** (*se ve todo, se aprende cayéndose, se veían*) · formal imperative (*póngase hielo*) and *tú/vosotros* imperative (*no mires, doblad, poned*) · *hacerse daño*, *dar miedo*, *me aprietan* · connectors *así que, mientras, de repente, al principio, antes de*\n"]
for sid, title, rows in SCENES:
    md.append(f"## Scene {sid} · {title}\n| # | Spanish | English |\n|---|---|---|")
    base = (int(sid) - 1) * 5
    for j, (es, en) in enumerate(rows): md.append(f"| {base+j+1} | {es} | {en} |")
    md.append("")
md.append("## Questions (after the story)\n| # | Spanish | English |\n|---|---|---|")
for i, (q, e) in enumerate(Q): md.append(f"| Q{i+1} | {q} | {e} |")
md.append("\n## 16 words (DELE A2–B1)\n| # | Spanish | English |\n|---|---|---|")
for i, (v, e) in enumerate(V): md.append(f"| {i+1} | {v} | {e} |")
md.append("\n## 3 expressions from Spain\n| Expression | Explanation | Example from the story |\n|---|---|---|")
for s, e, x in S: md.append(f"| {s} | {e} | line {x}: {L[f'F{x:03d}']['text']} |")
md.append("\n## Host lines (Cristina, English)\n- **Opening:** " + host["M001"]["text"] + "\n- **Closing question:** " + host["M008"]["text"] + "\n- **Subscribe:** " + host["M009"]["text"])
md.append("\n**Spin-off (Mon 1 Feb):** `content/spinoffs/semana-12/PRODUCTION_PACK.md`: 4 conversations: renting skis (usted) · the ski lesson · the first-aid post (usted) · free tapas in Granada (usted).")
md.append(f"\n**Recording:** about {sum(len(v['text']) for v in out.values()):,} ElevenLabs characters (main) + about 2,700 (spin-off).")
open(f"{EP}/STORY_FOR_APPROVAL.md", "w").write("\n".join(md) + "\n")

# ---------- spin-off pack ----------
CONV = [
("En la tienda de alquiler", "Renting skis", "Paco", [
 ("Paco", "Buenos días. ¿Qué necesita?", "Good morning. What do you need?"),
 ("Mateo", "Buenos días. Quiero alquilar unos **esquís**. Es mi primera vez.", "Good morning. I'd like to rent some skis. It's my first time."),
 ("Paco", "¡Bienvenido a la **nieve**! ¿Qué número calza?", "Welcome to the snow! What shoe size do you take?"),
 ("Mateo", "Un cuarenta y tres.", "A forty-three."),
 ("Paco", "Tome, pruébese estas botas. ¿Qué tal le quedan?", "Here, try on these boots. How do they fit?"),
 ("Mateo", "Me **aprietan** un poco. ¿Tiene un número más?", "They're a bit tight. Do you have a size bigger?"),
 ("Paco", "Es normal, las botas de esquí tienen que ir ajustadas. Camine un poco.", "That's normal, ski boots have to be tight. Walk around a bit."),
 ("Mateo", "Ah, sí, ahora están mejor. ¿Necesito también un **casco**?", "Oh yes, they're better now. Do I need a helmet too?"),
 ("Paco", "Sí, el casco es obligatorio para la clase. Y aquí tiene los **bastones**.", "Yes, the helmet is compulsory for the lesson. And here are your poles."),
 ("Mateo", "¿Cuánto cuesta todo?", "How much does it all cost?"),
 ("Paco", "Cuarenta euros por día. Si lo alquila para dos días, son ochenta.", "Forty euros a day. If you rent it for two days, it's eighty."),
 ("Mateo", "Perfecto, para dos días. ¿Dónde está la escuela de esquí?", "Perfect, for two days. Where's the ski school?"),
 ("Paco", "Justo enfrente, al lado del **telesilla**. ¡Que lo pase bien!", "Right opposite, next to the chairlift. Have a great time!"),
], ["¿Qué número calza?", "Pruébese estas botas.", "Me aprietan un poco.", "¿Tiene un número más?", "Es obligatorio.", "¡Que lo pase bien!"],
 [["¿Qué número calza?", "What shoe size do you take? (formal)"], ["Pruébese estas botas.", "Try on these boots. (formal)"], ["Me aprietan un poco.", "They're a bit tight."], ["¿Tiene un número más?", "Do you have a size bigger?"], ["Es obligatorio.", "It's compulsory."], ["¡Que lo pase bien!", "Have a great time! (formal)"]]),
("En la clase de esquí", "The first ski lesson", "Lucia", [
 ("Lucia", "¡Hola! Soy Lucía, tu profesora. ¿Cómo te llamas?", "Hi! I'm Lucía, your instructor. What's your name?"),
 ("Mateo", "Me llamo Mateo. ¿Este es el grupo de **principiantes**?", "My name's Mateo. Is this the beginners' group?"),
 ("Lucia", "Sí. ¿Has esquiado alguna vez?", "Yes. Have you ever skied?"),
 ("Mateo", "No, nunca. Y los otros alumnos son niños… ¡qué vergüenza!", "No, never. And the other students are children… how embarrassing!"),
 ("Lucia", "No pasa nada. Los adultos también aprenden rápido.", "It's fine. Adults learn fast too."),
 ("Mateo", "¿Qué tengo que hacer primero?", "What do I have to do first?"),
 ("Lucia", "**Dobla las rodillas** y pon los esquís en forma de pizza.", "Bend your knees and put your skis in a pizza shape."),
 ("Mateo", "¿Así? ¿Lo hago bien?", "Like this? Am I doing it right?"),
 ("Lucia", "Muy bien. Ahora no mires los esquís. Mira hacia delante.", "Very good. Now don't look at your skis. Look ahead."),
 ("Mateo", "¡Ay! ¡Me he **caído**!", "Ow! I've fallen over!"),
 ("Lucia", "Tranquilo, todo el mundo se cae. ¿Te has **hecho daño**?", "Relax, everyone falls. Have you hurt yourself?"),
 ("Mateo", "No, estoy bien. ¡Solo tengo nieve por todas partes!", "No, I'm fine. I've just got snow everywhere!"),
 ("Lucia", "Pues arriba. ¡Vamos a intentarlo otra vez!", "Up you get, then. Let's try again!"),
], None,
 [["¿Has esquiado alguna vez?", "Have you ever skied?"], ["¡Qué vergüenza!", "How embarrassing!"], ["No pasa nada.", "It's fine. / No problem."], ["Dobla las rodillas.", "Bend your knees."], ["¿Lo hago bien?", "Am I doing it right?"], ["¿Te has hecho daño?", "Have you hurt yourself?"]]),
("En el puesto de socorro", "At the first-aid post", "Enfermero", [
 ("Enfermero", "Hola, buenas tardes. ¿Qué le ha pasado?", "Hello, good afternoon. What happened to you?"),
 ("Mateo", "Me he caído y me duele la **muñeca**.", "I fell over and my wrist hurts."),
 ("Enfermero", "A ver… ¿Le duele si la muevo así?", "Let's see… Does it hurt if I move it like this?"),
 ("Mateo", "Un poco, pero puedo moverla.", "A little, but I can move it."),
 ("Enfermero", "¿Cómo fue la caída?", "How did you fall?"),
 ("Mateo", "Iba muy despacio, pero mis esquís se cruzaron y caí sobre la mano.", "I was going very slowly, but my skis crossed and I fell on my hand."),
 ("Enfermero", "Tranquilo, no está rota. Es solo un golpe.", "Don't worry, it isn't broken. It's just a knock."),
 ("Mateo", "¡Qué alivio! ¿Qué tengo que hacer?", "What a relief! What do I have to do?"),
 ("Enfermero", "Póngase hielo esta noche, quince minutos cada dos horas.", "Put some ice on it tonight, fifteen minutes every two hours."),
 ("Mateo", "¿Puedo esquiar mañana?", "Can I ski tomorrow?"),
 ("Enfermero", "Si no le duele mucho, sí. Pero tenga cuidado y no haga esfuerzos.", "If it doesn't hurt much, yes. But be careful and don't strain it."),
 ("Mateo", "Muchas gracias. ¿Tengo que pagar algo?", "Thank you very much. Do I have to pay anything?"),
 ("Enfermero", "No, no hace falta. ¡Ánimo, y hasta mañana en las pistas!", "No, there's no need. Chin up, and see you on the slopes tomorrow!"),
], None,
 [["¿Qué le ha pasado?", "What happened to you? (formal)"], ["Me duele la muñeca.", "My wrist hurts."], ["¿Le duele si la muevo?", "Does it hurt if I move it? (formal)"], ["No está rota.", "It isn't broken."], ["Póngase hielo.", "Put some ice on it. (formal)"], ["Tenga cuidado.", "Be careful. (formal)"]]),
("En un bar de Granada", "Free tapas in Granada", "Camarero", [
 ("Camarero", "¡Buenas tardes! ¿Qué le pongo?", "Good afternoon! What can I get you?"),
 ("Mateo", "Una caña, por favor.", "A small beer, please."),
 ("Camarero", "Aquí tiene. Y su tapa: una tostada con jamón.", "Here you are. And your tapa: toast with ham."),
 ("Mateo", "¡Pero yo no he pedido comida!", "But I haven't ordered any food!"),
 ("Camarero", "En Granada, con cada bebida, la tapa es gratis.", "In Granada, the tapa is free with every drink."),
 ("Mateo", "¡Qué maravilla! En Madrid no es así.", "How wonderful! It isn't like that in Madrid."),
 ("Camarero", "¿Viene de la sierra? Tiene cara de cansado.", "Have you come from the mountains? You look tired."),
 ("Mateo", "Sí, he esquiado por primera vez. ¡Estoy hecho polvo!", "Yes, I've been skiing for the first time. I'm shattered!"),
 ("Camarero", "¡Enhorabuena! ¿Le pongo otra caña?", "Congratulations! Shall I get you another beer?"),
 ("Mateo", "Vale, pero esta vez una sin alcohol. Tengo que coger el tren.", "OK, but an alcohol-free one this time. I have to catch the train."),
 ("Camarero", "Muy bien. Con esta le pongo unas patatas a lo pobre.", "Very good. With this one I'll give you some patatas a lo pobre."),
 ("Mateo", "Mmm, ¡qué buenas! ¿Me cobra, por favor?", "Mmm, they're delicious! Can I pay, please?"),
 ("Camarero", "Son cinco euros. ¡Buen viaje y vuelva pronto!", "That's five euros. Have a good trip and come back soon!"),
], None,
 [["¿Qué le pongo?", "What can I get you? (formal)"], ["Una caña, por favor.", "A small beer, please."], ["¿Le pongo otra?", "Shall I get you another one?"], ["Estoy hecho polvo.", "I'm shattered."], ["¿Me cobra, por favor?", "Can I pay, please?"], ["¡Vuelva pronto!", "Come back soon! (formal)"]]),
]
pk = ["# Spin-off · EP12 · *Mi primera vez en la nieve*: Conversaciones\n",
"**Main video:** SUNDAY EP12 (Mateo's first ski weekend in Sierra Nevada), Sun 31 Jan 2027 · **Spin-off:** Mon 1 Feb 2027 · **A2–B1** · Spanish from Spain",
"**Main character: MATEO** (EP07–EP09). `main_speaker: \"Mateo\"`. Thumbnail B only (speech bubbles).",
"**Voices (proposed):** Mateo = El Faraon `MQOw6rAjjxLeifjqjuCo` · Paco = Pablo `dabBScGPxrhZRE621vIm` · Lucia = Violeta `jQvo2VZEqNV6YXEBghzl` · Enfermero = Marco `QdeV7TsH9psct2D4UdTk` · Camarero = Dani `7QQzpAyzlKTVrRzQJmTE` · openings = Daniel (English). eleven_v4, slowed 0.7×.",
"**Grammar in the conversations:** usted vs tú (rental shop, first aid and bar are formal; the lesson is informal) · formal imperative (*pruébese, camine, póngase, tenga cuidado*) · tú imperative (*dobla, pon, no mires*) · pretérito perfecto (*¿Has esquiado alguna vez?, me he caído, ¿qué le ha pasado?*) · indefinido vs imperfecto (*iba despacio… se cruzaron*) · *me aprietan, me duele* · *¿Qué le pongo? / ¿Me cobra?*",
"**Status:** DRAFT. Dialogues waiting for the owner's approval.\n", "Bold = words reused from the Sunday story.\n", "---\n"]
for i, (es, en, other, rows, _, kp) in enumerate(CONV):
    pk.append(f"## Conversation {i+1} · {es} ({en})\n| # | Who | Spanish | English |\n|---|---|---|---|")
    for j, (w, s, e) in enumerate(rows): pk.append(f"| {j+1} | {w} | {s} | {e} |")
    pk.append("\n**Key phrases:** " + " · ".join(k[0] for k in kp) + "\n")
pk.append("**Thumbnail B bubbles (proposal):** «¡Vaya tortazo!» · «¿Lo hago bien?»")
open(f"{SP}/PRODUCTION_PACK.md", "w").write("\n".join(pk) + "\n")
json.dump({"titles": [[c[0], c[1]] for c in CONV], "key_phrases": [c[5] for c in CONV], "others": [c[2] for c in CONV]},
          open(f"{SP}/_draft_config_bits.json", "w"), ensure_ascii=False, indent=1)

# ---------- Gemini prompts ----------
STYLE = "Style: Japanese retro travel-poster anime, warm detailed illustration, crisp linework, cel shading, soft golden light, rich warm colours, adult proportions, naturally sized eyes. Not 3D, not photorealistic, not pixel art."
FRAME = " One single full frame, 16:9."
END = "No text, letters, numbers, legible signs, logos, watermarks, grid, panels or split frames. Five fingers per hand."
SHEET_END = "No text, letters, numbers, labels, names, logos, watermarks, panels or grids."
LAY = "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left; in the middle full body front, three-quarter and back views; on the right three small head close-ups ({}). Same face, hair, clothes and colours in every view."
D = {
"mateo": "Mateo exactly as in his attached character sheet (mid-40s, medium-length tousled dark auburn-brown wavy hair, light-medium warm tan skin, natural-sized brown eyes, light stubble, friendly face)",
"lucia": "Lucía exactly as in her attached character sheet (about 30, sun-tanned olive skin, long dark-brown hair in a low braid, dark eyes of natural size, bright red ski-instructor jacket with no logo, black ski trousers)",
"paco": "Paco exactly as in his attached character sheet (about 55, bald on top with short grey hair at the sides, thick grey moustache, round friendly face, rosy cheeks, navy fleece over a red checked shirt)",
"enfermero": "the nurse exactly as in his attached character sheet (about 35, short brown hair, short neat beard, light skin, white first-aid jacket with a plain green cross shape and no letters, dark trousers)",
"camarero": "the waiter exactly as in his attached character sheet (about 60, grey hair combed back, thin grey moustache, olive skin, white shirt, black waistcoat, a white cloth over his shoulder)"}
TRAVEL = "Travel outfit: dark-green padded winter parka, grey knitted beanie, mustard-yellow scarf, dark jeans, brown boots, a brown backpack"
SKI = "Ski outfit: orange-and-navy ski jacket with no logos, grey ski trousers, black gloves, a black rental ski helmet and goggles (in scenes the goggles are pushed up on the helmet and his face is clearly visible)"
MT = "Mateo wears his travel outfit (dark-green parka, grey beanie, mustard scarf, jeans, brown boots)."
MS = "Mateo wears his ski outfit (orange-and-navy ski jacket, grey ski trousers, black gloves, black helmet with the goggles pushed up), face clearly visible."
MH = "Mateo has taken off his helmet and jacket: he wears a cosy grey knitted jumper and grey ski trousers."
sheets = [
("sheet-mateo-ski", "📎 Attach 2 images of Mateo: the sheet-mateo-camino you made for EP09 + 1 EP08 image of him",
 "Create a character reference sheet of the man in the attached images, keeping his exact face, hair and build. Do not redesign him. " + STYLE +
 "\n\nCharacter: Mateo, mid-40s, medium-length tousled dark auburn-brown wavy hair, light-medium warm tan skin, natural-sized brown eyes, light stubble, friendly face. " + TRAVEL + ". " + SKI + ".\n\n"
 "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left; in the middle full body front view in the travel outfit, full body front in the ski outfit with the helmet on and goggles pushed up (face clearly visible), and full body three-quarter in the ski outfit; on the right three small head close-ups (amazed, covered in snow and laughing, proud). Same face, hair and colours in every view."),
("sheet-lucia", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: Lucía, a ski instructor from Granada, about 30, athletic, sun-tanned olive skin, long dark-brown hair in a low braid, dark-brown eyes of natural size, a wide confident smile, small silver hoop earrings. Outfit: bright red ski-instructor jacket with no logo, black ski trousers, black gloves, white ski helmet, sunglasses pushed up on the helmet.\n\n" + LAY.format("explaining, laughing, clapping and proud")),
("sheet-paco", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: Paco, a ski-rental shop owner, about 55, stocky with a round belly, bald on top with short grey hair at the sides, thick grey moustache, round friendly face with rosy cheeks, brown eyes of natural size. Outfit: navy fleece over a red checked flannel shirt, dark trousers, grey snow boots.\n\n" + LAY.format("friendly smile, thinking, laughing")),
("sheet-enfermero", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: a Spanish first-aid nurse at a ski resort, about 35, short brown hair, short neat beard, light skin, calm green eyes of natural size, kind serious face. Outfit: white first-aid jacket with a plain green cross shape and no letters, dark-grey trousers, black snow boots.\n\n" + LAY.format("listening, examining, reassuring smile")),
("sheet-camarero", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: a traditional Granada bar waiter, about 60, slim, grey hair combed back, thin grey moustache, olive skin, warm brown eyes of natural size, a cheeky friendly smile. Outfit: white long-sleeved shirt, black waistcoat, black trousers, a white cloth over his shoulder.\n\n" + LAY.format("welcoming smile, winking, laughing")),
]
def sheet_md(n0):
    return "\n".join(f"### {n0+i} · {name}\n{att}\n```\n{body}\n\n{SHEET_END}\n```\n" for i, (name, att, body) in enumerate(sheets))
SHEETNAME = {"mateo": "sheet-mateo-ski"}
def scene(num, name, chars, outfit, body):
    att = " + ".join(SHEETNAME.get(c, "sheet-" + c) for c in chars) if chars else "(no attachment)"
    desc = (". ".join(D[c] for c in chars) + ". ") if chars else ""
    return f"### {num} · {name}\n📎 {att}\n```\n{desc}{outfit} {STYLE}{FRAME}\n\n{body}\n\n{END}\n```\n"
main = [
("scene-01 · Madrid, January: a new idea", ["mateo"], "Mateo wears a cosy navy jumper and jeans.", "Scene: Mateo's small Madrid flat on a grey January afternoon, rain on the window. He sits on the sofa with a laptop showing a blurred snowy mountain photo (no text on screen) and a mug of coffee, smiling with sudden excitement, as if he has just had a great idea."),
("scene-02 · Up the mountain", ["mateo"], MT, "Scene: Mateo has just stepped off a bus at a snowy Spanish ski resort village high in the mountains, bright winter sun, snowy peaks, wooden-and-stone buildings with snow on the roofs, skiers far away. Mateo hugs himself and shivers comically, breath visible in the cold air, pulling his beanie down, a funny 'it's freezing!' face."),
("scene-03 · At the ski-rental shop", ["mateo", "paco"], MT + " His parka is open.", "Scene: inside a cosy wooden ski-rental shop, rows of skis and ski boots on racks (no logos, no writing). Paco hands Mateo a pair of enormous ski boots across the counter with a big friendly smile; Mateo looks at the boots, surprised by how big and stiff they are."),
("scene-04 · The ski lesson", ["mateo", "lucia"], MS, "Scene: a gentle snowy beginners' area at the ski resort, sunny morning. Lucía demonstrates the 'pizza' position with her skis in a V shape, knees bent, smiling. Behind her, five small children in colourful ski suits and helmets copy her perfectly; Mateo, among them and much taller, tries clumsily with a concentrated, slightly comic face."),
("scene-05 · The first fall", ["mateo"], MS, "Scene: a small beginners' slope. Mateo has just fallen in the snow, lying on his back with his skis crossed in the air and snow on his face, laughing at himself. Two small children in colourful ski suits nearby point and laugh in a friendly way. Sunny, bright snow."),
("scene-06 · Trying again", ["mateo", "lucia"], MS, "Scene: on the beginners' slope. Lucía holds out her hand to help Mateo get up from the snow, encouraging him with a warm smile and pointing ahead down the slope; Mateo takes her hand, snow on his jacket, determined. A small child skis past fast in the background."),
("scene-07 · At the first-aid post", ["mateo", "enfermero"], MS + " He holds his helmet under one arm.", "Scene: inside a small wooden first-aid hut at the ski resort, a bench, a shelf of plain white boxes (no writing), a window with snow outside. The nurse gently examines Mateo's right wrist; Mateo grimaces a little but listens, relieved."),
("scene-08 · Evening by the fire", ["mateo", "lucia"], MH + " Lucía wears a cosy cream jumper.", "Scene: the warm lounge of a mountain hotel at night, a stone fireplace with a crackling fire, wooden beams, snow falling outside the dark window. Mateo sits in an armchair, exhausted, with a big mug of hot chocolate and an ice pack on his wrist; Lucía stands beside him, smiling and encouraging him."),
("scene-09 · The chairlift", ["mateo", "lucia"], MS + " Lucía wears her red instructor jacket and white helmet.", "Scene: Mateo and Lucía sit side by side on a two-seat chairlift high above the snowy slopes, bright blue sky. Mateo grips the safety bar, a little nervous but amazed by the view; Lucía points into the distance, where snowy mountains fade into a faint blue line of the sea far away."),
("scene-10 · The green run", ["mateo"], MS, "Scene: a wide, gentle sunny ski run with blue sky and snowy peaks. Mateo skis down by himself, knees bent, making a smooth turn, arms balanced with his poles, a calm, happy, focused face, snow spraying lightly behind his skis."),
("scene-11 · ¡Enhorabuena, Mateo!", ["mateo", "lucia"], MS, "Scene: at the bottom of the ski run. Lucía claps and cheers; Mateo raises both poles in the air in triumph with a huge proud smile; the five small children from his group jump and cheer around them. Golden afternoon sun on the snow."),
("scene-12 · Free tapas in Granada", ["mateo", "camarero"], MT + " His parka is open.", "Scene: a lively traditional tapas bar in Granada at dusk, tiled walls, hanging hams, wooden bar (no writing). Through the open door, the Alhambra glows warm on its hill. The waiter places a small plate of toast with ham next to Mateo's small glass of beer; Mateo looks surprised and delighted."),
]
gm = ["# EP12 MAIN · Mi primera vez en la nieve (Mateo) · Gemini prompts\n",
"Story: Mateo's first ski weekend in Sierra Nevada (Granada), with instructor Lucía, ending with free tapas in Granada. A2–B1. Publishes Sun 31 Jan 2027.",
"Make the 5 character sheets FIRST, then attach them to the scenes as marked (📎). Upload order: sheets → scene-01 … scene-12 → thumb-art. Full-size originals, 16:9. The same 5 sheets are used for the spin-off (Mon 1 Feb).\n",
"## Character sheets\n", sheet_md(1), "## Scenes (story lines 1–5, 6–10 … 56–60)\n"]
for i, (nm, c, o, b) in enumerate(main): gm.append(scene(i + 6, nm, c, o, b))
gm.append(f"### 18 · thumb-art\n📎 sheet-mateo-ski\n```\n{D['mateo']}. {MS} {STYLE}{FRAME}\n\nYouTube thumbnail art: Mateo on the RIGHT, face large and close to the camera, sitting in the snow with snow on his helmet and face, laughing with a big surprised, happy expression, one ski sticking up behind him. Behind him, softly out of focus, sunny snowy peaks of Sierra Nevada and a chairlift. Leave the left half calm and empty for a title added later.\n\nNo text, letters, numbers, logos, watermarks, panels or grids in the image.\n```\n")
open(f"{EP}/GEMINI_PROMPTS.md", "w").write("\n".join(gm))

sp = [("01A", "Rental shop (wide)", "paco", MT + " His parka is open.", "Scene: inside a cosy wooden ski-rental shop, racks of skis and boots (no logos, no writing). Mateo on the LEFT, Paco on the RIGHT behind the counter, facing each other, shown from the waist up, faces in the upper half of the frame. Paco holds up a pair of big ski boots with a friendly smile; Mateo looks curious."),
("01B", "Rental shop (closer)", "paco", MT + " His parka is open.", "Scene: closer shot in the ski-rental shop. Mateo on the LEFT, holding a black ski helmet and grimacing comically as if his boots are tight; Paco on the RIGHT laughing, handing him a pair of ski poles. Both from the waist up, faces in the upper half."),
("02A", "Ski lesson (wide)", "lucia", MS, "Scene: the snowy beginners' area of a ski resort on a sunny morning, small children in colourful ski suits softly out of focus behind. Mateo on the LEFT, Lucía on the RIGHT, facing each other, from the waist up, faces in the upper half. Lucía welcomes him with a big smile and a wave; Mateo looks a little embarrassed."),
("02B", "Ski lesson (closer)", "lucia", MS + " A little snow on his jacket and helmet.", "Scene: closer shot on the beginners' slope. Mateo on the LEFT, laughing with snow on his face after a fall; Lucía on the RIGHT holding out a hand to help him, encouraging. Both from the waist up, faces in the upper half."),
("03A", "First-aid post (wide)", "enfermero", MS + " He holds his helmet under one arm.", "Scene: inside a small wooden first-aid hut at the ski resort, a window with snow outside, a shelf of plain white boxes (no writing). Mateo on the LEFT holding his right wrist, worried; the nurse on the RIGHT, facing him, listening. Both from the waist up, faces in the upper half."),
("03B", "First-aid post (closer)", "enfermero", MS + " He holds his helmet under one arm.", "Scene: closer shot in the first-aid hut. Mateo on the LEFT, relieved and smiling; the nurse on the RIGHT holding up a small ice pack, explaining kindly. Both from the waist up, faces in the upper half."),
("04A", "Granada tapas bar (wide)", "camarero", MT + " His parka is open.", "Scene: a lively traditional tapas bar in Granada at dusk, tiled walls, hanging hams, a wooden bar (no writing); through the door the Alhambra glows on its hill. Mateo on the LEFT at the bar with a small glass of beer; the waiter on the RIGHT behind the bar placing a small plate of toast with ham in front of him. Both from the waist up, faces in the upper half."),
("04B", "Granada tapas bar (closer)", "camarero", MT + " His parka is open.", "Scene: closer shot at the Granada bar. Mateo on the LEFT, tired but happy, tasting a small plate of fried potatoes; the waiter on the RIGHT winking with a cheeky smile, a white cloth over his shoulder. Both from the waist up, faces in the upper half."),
]
so = ["# Spin-off EP12 · Conversaciones en la nieve · Gemini prompts\n",
"Use the **same 5 character sheets as EP12 Main** (sheet-mateo-ski, sheet-lucia, sheet-paco, sheet-enfermero, sheet-camarero); their prompts are in `content/sunday/ep12/GEMINI_PROMPTS.md`, prompts 1–5. If you start a new Gemini chat, make them again first.",
"In every scene Mateo is on the LEFT and the other person on the RIGHT, both from the waist up, so the speech bubbles fit. Send the images back labelled 01A … 04B. No thumbnail prompt: conversation videos use thumbnail B (speech bubbles on the EP12 thumb-art). Publishes Mon 1 Feb 2027.\n",
"## Scenes\n"]
for i, (code, nm, other, o, b) in enumerate(sp): so.append(scene(f"{i+1} · {code}", nm, ["mateo", other], o, b))
open(f"{SP}/GEMINI_PROMPTS.md", "w").write("\n".join(so))
print("ok", sum(len(v["text"]) for v in out.values()), sum(len(s) for c in CONV for _, s, _ in c[3]))
