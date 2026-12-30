# EP12 v2: rewritten with the owner's story formula (content/STORY-FORMULA.md, 30 Dec 2026):
# problem title, English hook, the grammar point (tú imperative: "¡Para!" = stop, not “for”) causes the
# plot, a small laugh every few lines, a reversal (the pupil saves a child) and a warm last line,
# one-face thumbnail with no place names.
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from epgen import build, STYLE, LAY
v1 = open(os.path.join(here, "ep12_build.py")).read()
g = {}
exec(v1[v1.index("CONV = ["):v1.index("pk = [")], g)
exec(v1[v1.index("D = {"):v1.index("def sheet_md")].replace("STYLE", repr(STYLE)).replace("LAY.format", repr(LAY) + ".format"), g)
sp_src = v1[v1.index("sp = ["):]; sp_src = sp_src[:sp_src.index("\nso = [")]
g["STYLE"] = STYLE
exec(sp_src, g)
D, MT, MS, MH, CONV1 = g["D"], g["MT"], g["MS"], g["MH"], g["CONV"]
S = {}
S["ep"] = "ep12"; S["week"] = "semana-12"; S["main"] = "Mateo"; S["cfg_from"] = "ep09"
S["slug"] = "Senorita-SUNDAY-EP12-para-mateo-full-video-subtitled-1080p-v3"
S["slang"] = {"S01": "02", "S02": "05", "S03": "07"}
S["scenes"] = [
("01", "A little lie", [
 ("Hola, soy Mateo. Tengo cuarenta y cinco años y vivo en Madrid.", "Hi, I'm Mateo. I'm forty-five and I live in Madrid."),
 ("Un día de enero, mi compañero de trabajo Javi me dice: «Este fin de semana voy a esquiar a Sierra Nevada. ¿Vienes?».", "One day in January, my workmate Javi says to me: \"This weekend I'm going skiing in Sierra Nevada. Are you coming?\""),
 ("«¿Sabes esquiar?», me pregunta. Y yo, no sé por qué, le contesto: «¡Claro! Un poco».", "\"Can you ski?\" he asks me. And I, I don't know why, answer: \"Of course! A bit.\""),
 ("Es mentira. Nunca he esquiado. ¡Nunca he visto tanta nieve!", "It's a lie. I've never skied. I've never even seen that much snow!"),
 ("Esa noche busco en internet: «Cómo aprender a esquiar en un día». No es buena idea.", "That night I search online: \"How to learn to ski in one day.\" It's not a good idea."),
]),
("02", "Boots like a robot", [
 ("El sábado llegamos a la estación de esquí. ¡Hace un frío que pela!", "On Saturday we arrive at the ski resort. It's freezing cold!"),
 ("En la tienda de alquiler, Paco me da unas botas enormes y me dice: «Camine un poco».", "In the rental shop, Paco gives me some enormous boots and says: \"Walk around a bit.\""),
 ("Camino por la tienda como un robot. Paco se ríe: «¿Es su primera vez?».", "I walk around the shop like a robot. Paco laughs: \"Is it your first time?\""),
 ("«No, no…», digo yo. Pero Javi me mira con una sonrisa: él ya lo sabe todo.", "\"No, no…\" I say. But Javi looks at me with a smile: he already knows everything."),
 ("«Tranquilo, Mateo», me dice. «Te he apuntado a una clase de esquí. Es mi regalo».", "\"Relax, Mateo,\" he tells me. \"I've signed you up for a ski lesson. It's my present.\""),
]),
("03", "The grandad of the group", [
 ("La profesora se llama Lucía. Es de Granada y habla muy rápido.", "The instructor is called Lucía. She's from Granada and she talks very fast."),
 ("Miro a mis compañeros de clase: seis niños de siete u ocho años. ¡Yo soy el abuelo del grupo!", "I look at my classmates: six children aged seven or eight. I'm the grandad of the group!"),
 ("Un niño pequeño, Pablo, me mira y me pregunta: «¿Tú también eres principiante?».", "A little boy, Pablo, looks at me and asks: \"Are you a beginner too?\""),
 ("«Sí», le digo en voz baja. «Pero no se lo digas a nadie».", "\"Yes,\" I tell him quietly. \"But don't tell anyone.\""),
 ("Pablo me guiña un ojo: «Vale. Es nuestro secreto».", "Pablo winks at me: \"OK. It's our secret.\""),
]),
("04", "Make a pizza", [
 ("Lucía nos da instrucciones cortas: «¡Dobla las rodillas! ¡Mira adelante! ¡No mires los esquís!».", "Lucía gives us short instructions: \"Bend your knees! Look ahead! Don't look at your skis!\""),
 ("«Si quieres frenar, pon los esquís así, como una pizza», nos explica.", "\"If you want to brake, put your skis like this, like a pizza,\" she explains."),
 ("Los niños lo hacen perfecto. Yo pongo los esquís como… una pizza rota.", "The children do it perfectly. I put my skis like… a broken pizza."),
 ("Lucía me dice: «Muy bien, Mateo. Ahora baja despacio hasta la bandera roja».", "Lucía tells me: \"Very good, Mateo. Now go down slowly to the red flag.\""),
 ("Pero la nieve no conoce la palabra «despacio».", "But the snow doesn't know the word \"slowly\"."),
]),
("05", "¡Para, Mateo!", [
 ("Empiezo a bajar y voy cada vez más rápido.", "I start going down and I go faster and faster."),
 ("Lucía grita: «¡Para, Mateo! ¡Para!».", "Lucía shouts: \"¡Para, Mateo! ¡Para!\""),
 ("Y yo pienso: «¿Para? ¿Para qué? ¿Para quién? ¿Para dónde?». No entiendo nada.", "And I think: \"Para? For what? For whom? For where?\" I don't understand a thing."),
 ("No paro… y choco contra el muñeco de nieve de los niños.", "I don't stop… and I crash into the children's snowman."),
 ("Pablo grita: «¡Vaya tortazo!». Todos los niños se ríen, y yo también.", "Pablo shouts: \"What a wipeout!\" All the children laugh, and so do I."),
]),
("06", "Para means stop", [
 ("Lucía llega a mi lado: «¿Estás bien? ¿No me has oído? ¡Te he dicho “para”!».", "Lucía comes over to me: \"Are you OK? Didn't you hear me? I told you \"para\"!\""),
 ("«Sí, te he oído. Pero pensaba que “para” era “for”», le contesto.", "\"Yes, I heard you. But I thought \"para\" meant \"for\",\" I answer."),
 ("Lucía se ríe: «Aquí “para” es del verbo parar. ¡Significa “stop”!».", "Lucía laughs: \"Here \"para\" comes from the verb parar. It means \"stop\"!\""),
 ("Me duele un poco la muñeca, así que voy al puesto de socorro.", "My wrist hurts a bit, so I go to the first-aid post."),
 ("El enfermero me dice: «No está rota. Póngase hielo y no haga esfuerzos».", "The nurse tells me: \"It isn't broken. Put some ice on it and don't strain it.\""),
]),
("07", "Homework by the fire", [
 ("Por la noche, en el hotel, estoy hecho polvo.", "In the evening, at the hotel, I'm shattered."),
 ("Javi me trae un chocolate caliente: «Entonces… ¿sabes esquiar un poco?».", "Javi brings me a hot chocolate: \"So… can you ski a bit?\""),
 ("«Vale, vale. Te mentí. Nunca había esquiado», le confieso.", "\"OK, OK. I lied to you. I'd never skied before,\" I confess."),
 ("Javi se ríe: «¡Ya lo sabía! Nadie camina como un robot si sabe esquiar».", "Javi laughs: \"I knew it! Nobody walks like a robot if they can ski.\""),
 ("Antes de dormir, repito en voz alta: «Para, frena, dobla, mira. Para, frena, dobla, mira».", "Before I go to sleep, I repeat out loud: \"Stop, brake, bend, look. Stop, brake, bend, look.\""),
]),
("08", "The chairlift", [
 ("El domingo subo en el telesilla con Pablo. Está muy nervioso.", "On Sunday I go up on the chairlift with Pablo. He's very nervous."),
 ("«Mateo, tengo miedo», me dice. «Está muy alto».", "\"Mateo, I'm scared,\" he tells me. \"It's very high.\""),
 ("Ahora el profesor soy yo: «No mires abajo. Mira las montañas. ¡Mira, allí está el mar!».", "Now I'm the teacher: \"Don't look down. Look at the mountains. Look, there's the sea!\""),
 ("Pablo mira y sonríe. Desde arriba se ve el Mediterráneo, muy lejos.", "Pablo looks and smiles. From up here you can see the Mediterranean, far away."),
 ("«¿Ves? Nieve y mar en el mismo sitio. ¡Qué suerte tenemos!», le digo.", "\"See? Snow and sea in the same place. How lucky we are!\" I tell him."),
]),
("09", "The green run", [
 ("Bajamos por una pista verde, la más fácil. Lucía va delante.", "We go down a green run, the easiest one. Lucía goes in front."),
 ("Por primera vez, giro bien y doblo las rodillas. ¡Estoy esquiando!", "For the first time, I turn well and bend my knees. I'm skiing!"),
 ("Pero de repente, Pablo empieza a ir demasiado rápido.", "But suddenly, Pablo starts going too fast."),
 ("Va directo hacia un grupo de esquiadores que están parados.", "He's heading straight for a group of skiers who are standing still."),
 ("Lucía está lejos y no lo ve.", "Lucía is far away and doesn't see him."),
]),
("10", "The shortest word", [
 ("Respiro hondo y grito con todas mis fuerzas: «¡Pablo, para! ¡Haz la pizza!».", "I take a deep breath and shout as loud as I can: \"Pablo, stop! Make the pizza!\""),
 ("Pablo pone los esquís como una pizza perfecta… y para justo a tiempo.", "Pablo puts his skis in a perfect pizza… and stops just in time."),
 ("Los esquiadores aplauden. Pablo levanta los bastones, muy orgulloso.", "The skiers clap. Pablo raises his poles, very proud."),
 ("Yo estoy tan contento que me olvido de una cosa: frenar.", "I'm so happy that I forget one thing: to brake."),
 ("Y, claro… termino de cabeza en la nieve otra vez.", "And, of course… I end up head first in the snow again."),
]),
("11", "Teacher Mateo", [
 ("Lucía llega riéndose: «¡Muy bien, Mateo! Tú le has enseñado a parar… y ahora él te enseña a ti».", "Lucía arrives laughing: \"Well done, Mateo! You taught him to stop… and now he's teaching you.\""),
 ("Pablo me ayuda a levantarme y me da algo: «Toma, mi medalla de chocolate. Te la has ganado».", "Pablo helps me get up and gives me something: \"Here, my chocolate medal. You've earned it.\""),
 ("Es la mejor medalla de mi vida.", "It's the best medal of my life."),
 ("Al final del día, todos los niños me llaman «el profe Mateo».", "At the end of the day, all the children call me \"Teacher Mateo\"."),
 ("No sé esquiar muy bien… pero sé gritar «¡para!» como nadie.", "I can't ski very well… but I can shout \"stop!\" like nobody else."),
]),
("12", "A toast in Granada", [
 ("Por la tarde, Javi y yo bajamos a Granada a tomar algo.", "In the evening, Javi and I go down to Granada for a drink."),
 ("El camarero nos pone dos cañas y una tapa. ¡En Granada, la tapa es gratis con cada bebida!", "The waiter brings us two small beers and a tapa. In Granada, the tapa is free with every drink!"),
 ("Javi levanta su vaso: «¡Por el profe Mateo, el héroe de la pista verde!».", "Javi raises his glass: \"To Teacher Mateo, the hero of the green run!\""),
 ("«¡Para, para!», le digo. Y esta vez los dos sabemos qué significa.", "\"Stop, stop!\" I tell him. And this time we both know what it means."),
 ("Ahora lo sé: en la nieve, la palabra más importante es la más corta.", "Now I know: in the snow, the most important word is the shortest one."),
]),
]
S["host"] = {
 "M001": "Have you ever said \"Yes, of course!\" to something you had never done? Mateo has, and now he's on a ski slope for the first time. Listen for one tiny word that changes everything: \"¡Para!\". It doesn't mean \"for\". Three steps: listen with Spanish subtitles, then with the English translation, then at natural speed with no subtitles. Let's start!",
 "M008": "Thanks for listening. Tell me in the comments, in Spanish if you can: have you ever misunderstood a word in Spanish? Start with \"Una vez…\".",
 "M009": "Subscribe, so you do not miss Mateo's next story."}
S["Q"] = [("¿Qué le dice Mateo a Javi al principio? ¿Es verdad?", "What does Mateo tell Javi at the start? Is it true?"),
 ("¿Qué entiende Mateo cuando Lucía grita «¡Para!»? ¿Y qué significa de verdad?", "What does Mateo understand when Lucía shouts \"¡Para!\"? And what does it really mean?"),
 ("¿Y tú? ¿Alguna vez has entendido mal una palabra en español? ¿Qué pasó?", "And you? Have you ever misunderstood a word in Spanish? What happened?")]
S["S"] = [("¡Hace un frío que pela!", "\"Hace un frío que pela\" means \"It's freezing cold\". Literally, it's a cold that peels your skin. You hear it all winter in Spain.", 6),
 ("¡Vaya tortazo!", "\"Un tortazo\" is a big fall or a crash, and also a slap. \"¡Vaya tortazo!\" means \"What a wipeout!\". \"Darse un tortazo\" means to have a bad fall.", 25),
 ("¡Estoy hecho polvo!", "\"Estoy hecho polvo\" means \"I'm shattered\", completely exhausted. Literally, \"I'm made into dust\". A woman says \"estoy hecha polvo\".", 31)]
S["V"] = [("la estación de esquí", "the ski resort"), ("alquilar", "to rent, to hire"), ("apuntar a alguien a…", "to sign someone up for…"), ("el principiante", "the beginner"),
 ("doblar las rodillas", "to bend your knees"), ("frenar", "to brake, to slow down"), ("parar", "to stop (¡Para! = Stop!)"), ("chocar contra", "to crash into"),
 ("el muñeco de nieve", "the snowman"), ("la muñeca", "the wrist (also: the doll)"), ("el puesto de socorro", "the first-aid post"), ("mentir", "to lie (te mentí = I lied to you)"),
 ("el telesilla", "the chairlift"), ("la pista", "the ski run"), ("de repente", "suddenly"), ("justo a tiempo", "just in time")]
S["approval_head"] = """# EP12 · ¡Para, Mateo! (Stop, Mateo!) · Mateo · for approval (v2)

**v2 (30 Dec 2026), rewritten with the owner's story formula (`content/STORY-FORMULA.md`):** the title is now a problem, not "My First…"; the English opening asks a hook question; the grammar point (**tú imperative**: *¡Para!* = *Stop!*, not *para* = *for*) causes the plot twice: first the crash, then Mateo uses the same word to save little Pablo. A small laugh every few lines, a reversal (the pupil becomes "Teacher Mateo"), and a warm last line. The everyday problem (a white lie: "Of course I can ski!") comes first; Sierra Nevada is the flavour.
**YouTube title (proposal):** I Didn't Know "Para" Means STOP! 🇪🇸 Learn Spanish Commands (Imperative) with an Easy Story (A2–B1) · **Thumbnail:** one big face (Mateo, panicking, racing downhill) + **¡PARA!**, ES+UK flags, level badge, no place names.
**Publishes:** Sun 31 Jan 2027 (story) · Mon 1 Feb 2027 (conversations) · **Level:** A2–B1 · **Voices:** El Faraon reads Mateo's Spanish, Cristina hosts in English (as in EP07–EP09).
**Characters:** Mateo (45, EP07–EP09) · Javi, his workmate · Paco, at the ski-rental shop · Lucía, the ski instructor · Pablo, a 7-year-old boy in the ski class · a nurse at the first-aid post · a waiter in Granada
**Grammar in this story:** **tú imperative**, affirmative and negative (*dobla, mira, no mires, pon, baja, para, haz, no se lo digas*) vs **usted** imperative (*camine, póngase, no haga esfuerzos*) · **para** (for) vs **¡para!** (stop, from *parar*) · **pretérito perfecto** (*nunca he esquiado, te he apuntado, te he dicho*) · one past (*te mentí, nunca había esquiado*) · *se* impersonal (*se ve el mar*)"""
S["approval_spin"] = "**Spin-off (Mon 1 Feb):** `content/spinoffs/semana-12/PRODUCTION_PACK.md`: 4 conversations: renting skis (usted) · the ski lesson, now with the «¡Para!» mix-up · the first-aid post (usted) · free tapas in Granada (usted)."
S["pack_head"] = """# Spin-off · EP12 · *¡Para, Mateo!*: Conversaciones (v2)

**Main video:** SUNDAY EP12 (Mateo's ski weekend: “para” means stop!), Sun 31 Jan 2027 · **Spin-off:** Mon 1 Feb 2027 · **A2–B1** · Spanish from Spain
**Main character: MATEO** (EP07–EP09). `main_speaker: "Mateo"`. Thumbnail B only (speech bubbles).
**Voices (proposed):** Mateo = El Faraon `MQOw6rAjjxLeifjqjuCo` · Paco = Pablo `dabBScGPxrhZRE621vIm` · Lucia = Violeta `jQvo2VZEqNV6YXEBghzl` · Enfermero = Marco `QdeV7TsH9psct2D4UdTk` · Camarero = Dani `7QQzpAyzlKTVrRzQJmTE` · openings = Daniel (English). eleven_v4, slowed 0.7×.
**Grammar in the conversations:** tú imperative (*dobla, mira, no mires, pon, ¡para!*) vs usted imperative (*pruébese, camine, póngase, tenga cuidado*) · *para* vs *¡para!* · pretérito perfecto (*¿Has esquiado alguna vez?, ¿qué le ha pasado?*) · *me aprietan, me duele* · *¿Qué le pongo? / ¿Me cobra?*"""
c1, c2, c3, c4 = [list(c) for c in CONV1]
c2 = ("En la clase de esquí", "The ski lesson: ¡Para!", "Lucia", [
 ("Lucia", "¡Hola! Soy Lucía, tu profesora. ¿Has esquiado alguna vez?", "Hi! I'm Lucía, your instructor. Have you ever skied?"),
 ("Mateo", "Pues… un poco. Bueno, la verdad es que no. Nunca.", "Well… a bit. OK, the truth is, no. Never."),
 ("Lucia", "No pasa nada. Primero, **dobla las rodillas**.", "That's fine. First, bend your knees."),
 ("Mateo", "¿Así? ¿Lo hago bien?", "Like this? Am I doing it right?"),
 ("Lucia", "Muy bien. Ahora mira adelante. No mires los esquís.", "Very good. Now look ahead. Don't look at your skis."),
 ("Mateo", "Vale. ¿Y cómo **freno**?", "OK. And how do I brake?"),
 ("Lucia", "Pon los esquís como una pizza. Si vas rápido, haz la pizza.", "Put your skis like a pizza. If you're going fast, make the pizza."),
 ("Mateo", "Como una pizza. ¡Fácil! Allá voy…", "Like a pizza. Easy! Here I go…"),
 ("Lucia", "¡Despacio, Mateo! ¡Para! ¡Para!", "Slowly, Mateo! Stop! Stop!"),
 ("Mateo", "¿Para qué? ¿Para quién? ¡Aaay!", "For what? For whom? Aaagh!"),
 ("Lucia", "¿Estás bien? «Para» es del verbo **parar**. ¡Significa “stop”!", "Are you OK? \"Para\" comes from the verb parar. It means \"stop\"!"),
 ("Mateo", "¡Ahora lo entiendo! Pensaba que era «para», como “for”.", "Now I get it! I thought it was \"para\", like \"for\"."),
 ("Lucia", "Pues ya sabes la palabra más importante en la nieve. ¡Otra vez!", "Well, now you know the most important word in the snow. Again!"),
], [["¿Has esquiado alguna vez?", "Have you ever skied?"], ["Dobla las rodillas.", "Bend your knees."], ["¿Lo hago bien?", "Am I doing it right?"], ["No mires los esquís.", "Don't look at your skis."], ["¿Cómo freno?", "How do I brake?"], ["¡Para!", "Stop! (from parar)"]])
rows3 = list(c3[3])
rows3[4] = ("Enfermero", "¿Cómo fue la caída?", "How did you fall?")
rows3[5] = ("Mateo", "La profesora me gritó «¡Para!», pero no la entendí y choqué contra un **muñeco de nieve**.", "The instructor shouted \"Stop!\" at me, but I didn't understand her and I crashed into a snowman.")
rows3[6] = ("Enfermero", "¡Ja, ja! Tranquilo, no está rota. Es solo un golpe.", "Ha ha! Don't worry, it isn't broken. It's just a knock.")
S["conv"] = [(c1[0], c1[1], c1[2], c1[3], c1[5]), c2, (c3[0], c3[1], c3[2], rows3, c3[5]), (c4[0], c4[1], c4[2], c4[3], c4[5])]
S["bubbles"] = ["¡Para!", "¡Vaya tortazo!"]
D["javi"] = "Javi exactly as in his attached character sheet (about 40, tall and slim, short black curly hair, neat short black beard, light-brown skin, dark eyes of natural size, a cheeky grin)"
D["pablo"] = "Pablo exactly as in his attached character sheet (a 7-year-old boy, round cheerful face, rosy cheeks, short straight light-brown hair with a fringe, big gap-toothed smile, natural-sized hazel eyes; lime-green children's ski suit, small blue helmet)"
S["D"] = D
S["sheetname"] = {"mateo": "sheet-mateo-ski"}
TRAVEL = g.get("TRAVEL"); SKI = g.get("SKI")
sheets = g["sheets"]
S["sheets"] = [sheets[0],
 ("sheet-javi", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
  "\n\nCharacter: Javi, Mateo's workmate from Madrid, about 40, tall and slim, short black curly hair, neat short black beard, light-brown skin, dark eyes of natural size, a cheeky grin. Travel outfit: red padded jacket, black beanie, jeans, trainers. Ski outfit: black ski jacket with no logos, black ski trousers, grey helmet with goggles pushed up, face clearly visible.\n\n" + LAY.format("cheeky grin, laughing, raising a glass")),
 sheets[2], sheets[1],
 ("sheet-pablo", "(new character, no attachment)", "Create a character reference sheet. " + STYLE + " Child proportions for this character." +
  "\n\nCharacter: Pablo, a cheerful 7-year-old Spanish boy in a beginners' ski class, round face, rosy cheeks, short straight light-brown hair with a fringe, a big gap-toothed smile, hazel eyes of natural size. Outfit: lime-green children's ski suit with no logos, small blue ski helmet, orange mittens, short children's skis.\n\n" + LAY.format("winking, scared, proud")),
 sheets[3], sheets[4]]
S["sheets"][2] = (S["sheets"][2][0], S["sheets"][2][1], S["sheets"][2][2])
MSI = MS + " Lucía wears her red instructor jacket and white helmet."
S["main_scenes"] = [
("scene-01 · A little lie", ["mateo", "javi"], "Mateo wears a navy jumper and jeans. Javi wears a light-blue shirt.", "Scene: a bright Madrid office on a grey January day, desks, plants and computers with blank screens (no text). Javi leans on Mateo's desk, smiling and inviting him; Mateo gives a big confident thumbs up, but a single nervous drop of sweat runs down his temple."),
("scene-02 · Boots like a robot", ["mateo", "paco", "javi"], MT + " His parka is open. He wears enormous ski boots.", "Scene: inside a cosy wooden ski-rental shop, rows of skis and boots on racks (no logos, no writing). Mateo walks stiffly across the shop in huge ski boots like a robot, arms out for balance; behind the counter Paco laughs with his hand on his belly; Javi, leaning on a rack, grins knowingly."),
("scene-03 · The grandad of the group", ["mateo", "lucia", "pablo"], MS, "Scene: the snowy beginners' area of a ski resort on a sunny morning. Lucía stands in front of a line of six small children in colourful ski suits; tall Mateo stands at the end of the line, much bigger than everyone, looking embarrassed. Pablo, next to him, looks up at him and winks."),
("scene-04 · Make a pizza", ["mateo", "lucia", "pablo"], MSI, "Scene: the beginners' slope. Lucía demonstrates the 'pizza' position, skis in a neat V shape, knees bent. The children copy her perfectly; Mateo's skis are crossed in a messy, comic shape, arms waving, and Pablo giggles behind his mitten."),
("scene-05 · ¡Para, Mateo!", ["mateo", "pablo"], MS, "Scene: the beginners' slope, comic action moment. Mateo, out of control, skis straight into a big snowman built by the children, snow exploding everywhere, the snowman's carrot nose flying in the air; Pablo and the other children in the background laugh with their hands up. In the far background a small figure in a red instructor jacket waves her arms."),
("scene-06 · Para means stop", ["mateo", "lucia"], MSI, "Scene: Mateo sits in the snow covered in snow, pieces of the broken snowman around him, rubbing his right wrist; Lucía crouches beside him, laughing kindly and explaining with one hand raised like a 'stop' sign."),
("scene-07 · Homework by the fire", ["mateo", "javi"], MH + " Javi wears a cosy dark-red jumper.", "Scene: the warm lounge of a mountain hotel at night, a stone fireplace with a crackling fire, snow falling outside the dark window. Mateo sits exhausted in an armchair with an ice pack on his wrist, repeating words to himself with his eyes closed; Javi hands him a big mug of hot chocolate, laughing."),
("scene-08 · The chairlift", ["mateo", "pablo"], MS, "Scene: Mateo and Pablo sit side by side on a two-seat chairlift high above snowy slopes, bright blue sky. Pablo grips the safety bar, scared; Mateo calmly points into the distance, where snowy mountains fade into a faint blue line of the sea, and Pablo starts to smile."),
("scene-09 · The green run", ["mateo", "pablo"], MS, "Scene: a wide gentle sunny ski run. In the foreground Mateo skis well for the first time, knees bent, focused and happy. Further down, little Pablo goes much too fast, arms flailing, heading towards a group of adult skiers standing still and chatting, who haven't seen him."),
("scene-10 · The shortest word", ["mateo", "pablo"], MS, "Scene: the green run. Mateo, mid-slope, shouts with both hands around his mouth; just in front of the group of skiers, Pablo has stopped perfectly with his skis in a neat V shape, raising his poles proudly while the skiers clap."),
("scene-11 · Teacher Mateo", ["mateo", "lucia", "pablo"], MSI + " Snow on his helmet and face.", "Scene: the bottom of the green run, golden afternoon sun. Mateo sits in the snow after a head-first fall, laughing; Pablo helps pull him up and offers him a round gold-wrapped chocolate coin medal on a ribbon; Lucía claps, laughing, and the other children cheer."),
("scene-12 · A toast in Granada", ["mateo", "javi", "camarero"], MT + " His parka is open. " + "Javi wears his red padded jacket, open.", "Scene: a lively traditional tapas bar at dusk, tiled walls, hanging hams, a wooden bar (no writing). Javi raises his small glass of beer in a toast; Mateo laughs and holds up one hand like a 'stop' sign; the waiter puts a small plate of toast with ham in front of them."),
]
S["thumb_outfit"] = MS
S["thumb_body"] = "YouTube thumbnail art: Mateo on the RIGHT, his face large and close to the camera, eyes wide and mouth open in comic panic, racing downhill on skis out of control, arms flailing, snow spraying around him. Behind him, softly out of focus, white snow and blue sky only: no mountains, buildings or landmarks in focus. Leave the left half calm and empty for a big title added later."
S["prompts_head"] = """# EP12 MAIN · ¡Para, Mateo! (Mateo) · Gemini prompts · v2

Story: Mateo tells his workmate Javi "of course I can ski!" (he can't). In a ski class full of 7-year-olds, the instructor Lucía shouts "¡Para!" and Mateo thinks it means “for”… and crashes into the children's snowman. The next day he uses the same word to stop little Pablo just in time, and becomes "Teacher Mateo". A2–B1. Publishes Sun 31 Jan 2027.
Make the 7 character sheets FIRST, then attach them to the scenes as marked (📎). Upload order: sheets → scene-01 … scene-12 → thumb-art. Full-size originals, 16:9. The spin-off (Mon 1 Feb) uses Mateo, Paco, Lucía, the nurse and the waiter.
**Thumbnail:** one big expressive face, no landmarks; I add the title «¡PARA!», the ES+UK flags and the level badge.
"""
S["spin_prompts_head"] = """# Spin-off EP12 · ¡Para, Mateo!: Conversaciones · Gemini prompts · v2

Use the **same character sheets as EP12 Main** (sheet-mateo-ski, sheet-paco, sheet-lucia, sheet-enfermero, sheet-camarero); their prompts are in `content/sunday/ep12/GEMINI_PROMPTS.md`. If you start a new Gemini chat, make them again first.
In every scene Mateo is on the LEFT and the other person on the RIGHT, both from the waist up, so the speech bubbles fit. Send the images back labelled 01A … 04B. No thumbnail prompt: conversation videos use thumbnail B (speech bubbles on the EP12 thumb-art). Publishes Mon 1 Feb 2027.
"""
sp = [tuple(x) for x in g["sp"]]
sp[3] = ("02B", "Ski lesson (closer)", "lucia", MS + " Snow all over his jacket and helmet.", "Scene: closer shot on the beginners' slope, pieces of a broken snowman in the snow behind. Mateo on the LEFT, covered in snow, confused, one finger raised as if asking 'for what?'; Lucía on the RIGHT laughing, her hand raised flat like a 'stop' sign. Both from the waist up, faces in the upper half.")
S["spin_scenes"] = sp
build(S)
