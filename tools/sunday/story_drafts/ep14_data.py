import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import build, STYLE, LAY
S = {}
S["ep"] = "ep14"; S["week"] = "semana-14"; S["main"] = "Elena"; S["cfg_from"] = "ep11"
S["voice_names"] = {"es": "Cristina (Elena)", "en": "Daniel"}
S["slug"] = "Senorita-SUNDAY-EP14-mi-primera-cita-full-video-subtitled-1080p-v3"
S["slang"] = {"S01": "02", "S02": "05", "S03": "07"}
S["scenes"] = [
("01", "An invitation", [
 ("Hola, soy Elena. Tengo treinta y dos años y vivo en Madrid.", "Hi, I'm Elena. I'm thirty-two and I live in Madrid."),
 ("Desde enero entreno para mi primer triatlón con un club de mi barrio.", "Since January I've been training for my first triathlon with a club in my neighbourhood."),
 ("Mi entrenador se llama Rubén. Es simpático, paciente… y muy guapo.", "My coach is called Rubén. He's friendly, patient… and very handsome."),
 ("Un sábado de febrero, después de correr, Rubén se acerca un poco nervioso.", "One Saturday in February, after running, Rubén comes over to me, a little nervous."),
 ("«Elena, ¿te apetece cenar conmigo el domingo que viene? Es San Valentín».", "\"Elena, would you like to have dinner with me next Sunday? It's Valentine's Day.\""),
]),
("02", "Nuria saw everything", [
 ("Me pongo roja como un tomate y le digo que sí.", "I go as red as a tomato and say yes."),
 ("Nuria, mi amiga del club, lo ha visto todo y me guiña un ojo.", "Nuria, my friend from the club, has seen everything and winks at me."),
 ("«¡Por fin! Rubén lleva semanas mirándote», me dice riéndose.", "\"At last! Rubén has been looking at you for weeks,\" she says, laughing."),
 ("«¿De verdad? Pues yo no me había dado cuenta», le contesto.", "\"Really? Well, I hadn't noticed,\" I answer."),
 ("«Claro, tú solo mirabas el agua de la piscina», me dice Nuria.", "\"Of course, you only looked at the water in the pool,\" Nuria tells me."),
]),
("03", "What shall I wear?", [
 ("El miércoles, Nuria me acompaña a una tienda de ropa, porque no sé qué ponerme.", "On Wednesday, Nuria comes with me to a clothes shop, because I don't know what to wear."),
 ("Me pruebo un vestido rojo, pero no me siento yo misma.", "I try on a red dress, but I don't feel like myself."),
 ("Luego me pruebo una blusa verde y unos pantalones negros. ¡Me encantan!", "Then I try on a green blouse and some black trousers. I love them!"),
 ("«Esa ropa te queda genial. Estás guapísima», dice Nuria.", "\"Those clothes look great on you. You look gorgeous,\" says Nuria."),
 ("Pago la blusa y salimos de la tienda muy contentas.", "I pay for the blouse and we leave the shop very happy."),
]),
("04", "Booking a table", [
 ("Rubén me escribe: «¿Eliges tú el restaurante? Tú conoces mejor el centro».", "Rubén texts me: \"Will you choose the restaurant? You know the centre better.\""),
 ("Llamo a un restaurante en La Latina: «Quería reservar una mesa para dos el domingo».", "I call a restaurant in La Latina: \"I'd like to book a table for two on Sunday.\""),
 ("«Lo siento, para San Valentín está todo completo». ¡Y en el segundo restaurante, igual!", "\"Sorry, for Valentine's Day we're fully booked.\" And at the second restaurant, the same!"),
 ("Por fin, en un restaurante pequeño cerca de la Plaza Mayor, tienen una mesa… a las diez y media.", "At last, at a small restaurant near the Plaza Mayor, they have a table… at half past ten."),
 ("Bueno, en España cenamos tarde. ¡No pasa nada!", "Well, in Spain we have dinner late. No problem!"),
]),
("05", "Rain on the big night", [
 ("El domingo estoy como un flan. Me cambio de ropa tres veces.", "On Sunday I'm a bag of nerves. I change my clothes three times."),
 ("Al final, me pongo la blusa verde, los pantalones negros y mis pendientes de oro.", "In the end, I put on the green blouse, the black trousers and my gold earrings."),
 ("Quedamos a las diez en la Plaza Mayor, junto a la estatua del rey a caballo.", "We meet at ten in the Plaza Mayor, next to the statue of the king on his horse."),
 ("Pero empieza a llover muchísimo y no tengo paraguas.", "But it starts pouring with rain and I haven't got an umbrella."),
 ("Llego a la plaza empapada. ¡Mi pelo es un desastre!", "I arrive at the square soaking wet. My hair is a disaster!"),
]),
("06", "Yellow tulips", [
 ("Rubén me espera con un paraguas enorme y un ramo de flores.", "Rubén is waiting for me with an enormous umbrella and a bunch of flowers."),
 ("Cuando me ve, se ríe: «¿Hoy también has entrenado natación?».", "When he sees me, he laughs: \"Have you had swimming training today too?\""),
 ("Yo también me río, y los nervios desaparecen.", "I laugh too, and my nerves disappear."),
 ("Me da las flores: son tulipanes amarillos, mis favoritos.", "He gives me the flowers: yellow tulips, my favourites."),
 ("«¿Cómo sabías que me gustan los tulipanes?», le pregunto. «Me lo dijo Nuria», me confiesa.", "\"How did you know I like tulips?\" I ask him. \"Nuria told me,\" he confesses."),
]),
("07", "The wrong day", [
 ("Entramos en el restaurante, pero el camarero mira su lista y dice: «Lo siento, no tengo ninguna reserva a su nombre».", "We go into the restaurant, but the waiter looks at his list and says: \"Sorry, I haven't got a booking in your name.\""),
 ("«¡Pero llamé el lunes!», le digo. Él mira otra vez: «Ah, sí… su reserva es para el domingo que viene».", "\"But I phoned on Monday!\" I tell him. He looks again: \"Ah, yes… your booking is for next Sunday.\""),
 ("Me equivoqué de día. ¡Qué corte! Quiero desaparecer.", "I got the day wrong. How embarrassing! I want to disappear."),
 ("Rubén me coge la mano: «No te preocupes. Tengo una idea».", "Rubén takes my hand: \"Don't worry. I've got an idea.\""),
 ("Salimos a la calle debajo de su paraguas, sin saber adónde vamos.", "We go out into the street under his umbrella, without knowing where we're going."),
]),
("08", "Plan B", [
 ("Rubén me lleva a un bar pequeño y antiguo, cerca de la plaza.", "Rubén takes me to a small old bar near the square."),
 ("«Aquí venía con mi abuelo cuando era pequeño», me cuenta.", "\"I used to come here with my grandfather when I was little,\" he tells me."),
 ("Pedimos dos bocadillos de calamares y dos cañas. No es una cena romántica, ¡pero me encanta!", "We order two squid sandwiches and two small beers. It's not a romantic dinner, but I love it!"),
 ("El camarero, un señor mayor, nos pone una vela en la mesa: «Es San Valentín, ¿no?».", "The waiter, an older man, puts a candle on our table: \"It's Valentine's Day, isn't it?\""),
 ("Rubén y yo nos miramos y nos reímos.", "Rubén and I look at each other and laugh."),
]),
("09", "Talking for hours", [
 ("Hablamos durante horas: de nuestras familias, de viajes y de nuestros sueños.", "We talk for hours: about our families, about travelling and about our dreams."),
 ("Rubén me cuenta que antes era profesor de educación física en un colegio.", "Rubén tells me that he used to be a PE teacher at a school."),
 ("Yo le cuento que de pequeña me daba miedo el agua. «¡Y ahora vas a hacer un triatlón!», dice él.", "I tell him that when I was little I was scared of water. \"And now you're going to do a triathlon!\" he says."),
 ("Me doy cuenta de que con él me siento tranquila y feliz.", "I realise that with him I feel calm and happy."),
 ("De repente, el camarero nos dice: «Chicos, son las doce y media. ¡Vamos a cerrar!».", "Suddenly, the waiter tells us: \"Guys, it's half past twelve. We're closing!\""),
]),
("10", "A walk to the Royal Palace", [
 ("Fuera ya no llueve. Las calles mojadas brillan con las luces de la noche.", "Outside it isn't raining any more. The wet streets shine with the night lights."),
 ("Paseamos hasta el Palacio Real y miramos las luces de la ciudad.", "We walk to the Royal Palace and look at the city lights."),
 ("«Siento lo del restaurante», le digo.", "\"I'm sorry about the restaurant,\" I tell him."),
 ("«¿Por qué? Ha sido la mejor cena de San Valentín de mi vida», me contesta.", "\"Why? It's been the best Valentine's dinner of my life,\" he answers."),
 ("Entonces Rubén me da un beso. ¡Y otra vez me pongo roja como un tomate!", "Then Rubén kisses me. And once again I go as red as a tomato!"),
]),
("11", "Monday at the pool", [
 ("El lunes, a las siete de la mañana, llego a la piscina con una sonrisa enorme.", "On Monday, at seven in the morning, I arrive at the pool with a huge smile."),
 ("Nuria me mira y lo sabe todo: «¿Y bien? ¡Cuéntamelo todo!».", "Nuria looks at me and knows everything: \"Well? Tell me everything!\""),
 ("Le cuento lo de la reserva, la lluvia y el bar de los calamares.", "I tell her about the booking, the rain and the squid-sandwich bar."),
 ("Nuria se ríe tanto que casi se cae a la piscina.", "Nuria laughs so much that she almost falls into the pool."),
 ("«Lo importante no es el restaurante, sino la compañía», me dice.", "\"What matters isn't the restaurant, it's the company,\" she tells me."),
]),
("12", "A second date", [
 ("Rubén llega con su silbato y dice: «¡Venga, todos al agua! Hoy, veinte largos».", "Rubén arrives with his whistle and says: \"Come on, everyone in the water! Today, twenty lengths.\""),
 ("Pero antes de empezar, me guiña un ojo.", "But before we start, he winks at me."),
 ("Por cierto, la reserva del domingo que viene… ¡no la he cancelado!", "By the way, the booking for next Sunday… I haven't cancelled it!"),
 ("Así que ya tenemos plan para nuestra segunda cita.", "So we already have a plan for our second date."),
 ("Esta vez, eso sí, ¡voy a llevar paraguas!", "This time, though, I'm going to take an umbrella!"),
]),
]
S["host"] = {
 "M001": "Welcome! Elena is back, and it's Valentine's Day! Her coach Rubén invites her to dinner, but nothing goes to plan. Three steps: listen with Spanish subtitles, then with the English translation, then at natural speed with no subtitles. Let's start!",
 "M008": "Thanks for listening. Tell me in the comments: what is your idea of a perfect first date?",
 "M009": "Subscribe, so you do not miss Elena's next story."}
S["Q"] = [("¿Quién invita a Elena a cenar, y qué día?", "Who invites Elena to dinner, and on what day?"),
 ("¿Qué problema hay en el restaurante, y qué hacen después?", "What's the problem at the restaurant, and what do they do next?"),
 ("¿Celebras San Valentín? ¿Cómo sería tu primera cita ideal?", "Do you celebrate Valentine's Day? What would your ideal first date be like?")]
S["S"] = [("Ponerse rojo como un tomate", "\"Ponerse rojo como un tomate\" means \"to go as red as a tomato\": to blush. A woman says \"me pongo roja como un tomate\".", 6),
 ("Estar como un flan", "\"Estar como un flan\" means to be a bag of nerves. A flan is a wobbly crème caramel, and that's how you feel before an exam, an interview… or a date!", 21),
 ("¡Qué corte!", "\"¡Qué corte!\" means \"How embarrassing!\". You also hear \"me da corte\": \"I'm too embarrassed to\".", 33)]
S["V"] = [("apetecer", "to feel like (¿Te apetece…? = Would you like…?)"), ("la cita", "the date"), ("quedar con alguien", "to meet up with someone"), ("ponerse (la ropa)", "to put on (clothes)"),
 ("quedar bien", "to look good on, to suit"), ("reservar una mesa", "to book a table"), ("estar completo", "to be fully booked"), ("el paraguas", "the umbrella"),
 ("empapado", "soaking wet"), ("el ramo de flores", "the bunch of flowers"), ("equivocarse de día", "to get the day wrong"), ("la vela", "the candle"),
 ("darse cuenta de", "to realise"), ("el beso", "the kiss"), ("guiñar un ojo", "to wink"), ("lo importante", "what matters")]
S["approval_head"] = """# EP14 · Mi primera cita (My First Date) · Elena · for approval

**Publishes:** Sun 14 Feb 2027, Valentine's Day (story) · Mon 15 Feb 2027 (conversations) · **Level:** A2–B1 · **Voices:** Cristina reads Elena's Spanish, Daniel hosts in English (as in EP11).
**Characters:** Elena (32, EP01–EP03, EP11) · Rubén, her triathlon coach (EP11) · Nuria, her friend from the club (EP11) · a restaurant waiter · an older waiter in a traditional bar
**When:** February 2027, while Elena is still training for the April triathlon of EP11, so the two stories fit together.
**Grammar in this story:** **llevar + gerund** (*lleva semanas mirándote*) · **imperfecto** for the past (*aquí venía con mi abuelo, me daba miedo el agua*) vs **indefinido** (*me equivoqué de día, llamé el lunes*) · **pretérito perfecto** (*ha sido la mejor cena*) · *apetecer*, *quedar*, *quedar bien*, *darse cuenta de* · polite *quería* (*quería reservar una mesa*) · *lo importante no es… sino…*"""
S["approval_spin"] = "**Spin-off (Mon 15 Feb):** `content/spinoffs/semana-14/PRODUCTION_PACK.md`: 4 conversations: Rubén's invitation · choosing an outfit with Nuria · a problem with the booking (usted) · plan B at an old bar."
S["pack_head"] = """# Spin-off · EP14 · *Mi primera cita*: Conversaciones

**Main video:** SUNDAY EP14 (Elena's Valentine's date with Rubén), Sun 14 Feb 2027 · **Spin-off:** Mon 15 Feb 2027 · **A2–B1** · Spanish from Spain
**Main character: ELENA** (EP01–EP03, EP11). `main_speaker: "Elena"`. Thumbnail B only (speech bubbles).
**Voices (proposed):** Elena = Cristina `dNjJKg63Fr5AXwIdkATa` · Ruben = Marco `QdeV7TsH9psct2D4UdTk` (EP11) · Nuria = Lydia `SDVJaMLoJa7wc3s2sn7d` (EP11) · Maitre = Dani `7QQzpAyzlKTVrRzQJmTE` · Camarero = Pablo `dabBScGPxrhZRE621vIm` · openings = Daniel (English). eleven_v4, slowed 0.7×.
**Grammar in the conversations:** *¿Te apetece…?* · *¿A qué hora quedamos?* · *cuando* + subjunctive (*te escribo cuando reserve*) · *quedar bien* (*¿Qué tal te queda?*) · *lo importante es que* + subjunctive (*que estés cómoda*) · *hace dos años que no* · pretérito perfecto (*me he equivocado de día*) · usted at the restaurant vs vosotros at the bar (*¿Qué os pongo?*)"""
S["conv"] = [
("En la piscina", "Rubén's invitation", "Ruben", [
 ("Ruben", "¡Muy bien, Elena! Hoy has corrido muy rápido.", "Well done, Elena! You ran really fast today."),
 ("Elena", "Gracias, Rubén. ¡Estoy muerta!", "Thanks, Rubén. I'm dead!"),
 ("Ruben", "Oye… ¿tienes planes para el domingo que viene?", "Hey… have you got any plans for next Sunday?"),
 ("Elena", "Creo que no. ¿Por qué?", "I don't think so. Why?"),
 ("Ruben", "Es que… ¿te **apetece** cenar conmigo?", "It's just… would you like to have dinner with me?"),
 ("Elena", "¿El domingo? Pero… ¡es San Valentín!", "On Sunday? But… it's Valentine's Day!"),
 ("Ruben", "Ya lo sé. Por eso te lo pregunto.", "I know. That's why I'm asking."),
 ("Elena", "Vale, ¡sí! Me apetece mucho.", "OK, yes! I'd really like that."),
 ("Ruben", "¡Genial! ¿Eliges tú el restaurante? Tú conoces mejor el centro.", "Great! Will you choose the restaurant? You know the centre better."),
 ("Elena", "De acuerdo. ¿A qué hora **quedamos**?", "All right. What time shall we meet?"),
 ("Ruben", "¿A las nueve? ¿O es muy pronto?", "At nine? Or is that too early?"),
 ("Elena", "Depende del restaurante. Te escribo cuando reserve.", "It depends on the restaurant. I'll text you when I book."),
 ("Ruben", "Perfecto. Y ahora, ¡a estirar!", "Perfect. And now, time to stretch!"),
], [["¿Tienes planes para el domingo?", "Have you got plans for Sunday?"], ["¿Te apetece cenar conmigo?", "Would you like to have dinner with me?"], ["Me apetece mucho.", "I'd really like that."], ["¿Eliges tú?", "Will you choose?"], ["¿A qué hora quedamos?", "What time shall we meet?"], ["Te escribo cuando reserve.", "I'll text you when I book."]]),
("En la tienda de ropa", "Choosing an outfit", "Nuria", [
 ("Nuria", "¿Qué tal te queda el vestido rojo?", "How does the red dress look on you?"),
 ("Elena", "Bien, pero no me siento yo misma. Es demasiado elegante.", "Fine, but I don't feel like myself. It's too smart."),
 ("Nuria", "Entonces pruébate esta blusa verde con los pantalones negros.", "Then try this green blouse with the black trousers."),
 ("Elena", "Vale… ¿Y bien? ¿Qué te parece?", "OK… Well? What do you think?"),
 ("Nuria", "¡Te **queda** genial! El verde te favorece mucho.", "It looks great on you! Green really suits you."),
 ("Elena", "¿De verdad? No sé si es demasiado sencillo para San Valentín.", "Really? I don't know if it's too simple for Valentine's Day."),
 ("Nuria", "Es perfecto. Lo importante es que estés cómoda.", "It's perfect. What matters is that you're comfortable."),
 ("Elena", "Tienes razón. Y con mis pendientes de oro queda muy bonito.", "You're right. And it looks lovely with my gold earrings."),
 ("Nuria", "¿Y estás nerviosa?", "And are you nervous?"),
 ("Elena", "¡Estoy como un flan! Hace dos años que no tengo una **cita**.", "I'm a bag of nerves! I haven't had a date for two years."),
 ("Nuria", "Tranquila, Rubén es un encanto. Y lleva semanas mirándote.", "Relax, Rubén is a sweetheart. And he's been looking at you for weeks."),
 ("Elena", "¡Nuria! ¡Me estoy poniendo roja!", "Nuria! I'm going red!"),
 ("Nuria", "Venga, paga y vamos a tomar algo para celebrarlo.", "Come on, pay and let's go for a drink to celebrate."),
], [["¿Qué tal te queda?", "How does it look on you?"], ["Pruébate esta blusa.", "Try this blouse on."], ["¿Qué te parece?", "What do you think?"], ["Te queda genial.", "It looks great on you."], ["Lo importante es que estés cómoda.", "What matters is that you're comfortable."], ["Estoy como un flan.", "I'm a bag of nerves."]]),
("En el restaurante", "A problem with the booking", "Maitre", [
 ("Maitre", "Buenas noches. ¿Tienen reserva?", "Good evening. Do you have a booking?"),
 ("Elena", "Sí, una mesa para dos a las diez y media, a nombre de Elena.", "Yes, a table for two at half past ten, in the name of Elena."),
 ("Maitre", "Un momento… Lo siento, no tengo ninguna reserva a ese nombre.", "One moment… I'm sorry, I haven't got a booking in that name."),
 ("Elena", "¡No puede ser! Llamé el lunes por la mañana.", "That can't be! I phoned on Monday morning."),
 ("Maitre", "Déjeme mirar otra vez… Ah, sí, aquí está. Pero es para el domingo que viene.", "Let me look again… Ah yes, here it is. But it's for next Sunday."),
 ("Elena", "¿Para el domingo que viene? ¡Me he **equivocado de día**! ¡Qué corte!", "For next Sunday? I've got the wrong day! How embarrassing!"),
 ("Maitre", "No se preocupe, pasa a menudo.", "Don't worry, it happens a lot."),
 ("Elena", "¿Y no tienen ninguna mesa libre esta noche?", "And haven't you got any free table tonight?"),
 ("Maitre", "Lo siento mucho, hoy estamos **completos**. Es San Valentín.", "I'm very sorry, we're fully booked tonight. It's Valentine's Day."),
 ("Elena", "Lo entiendo. ¿Y la reserva del domingo que viene? ¿La cancelo?", "I understand. And next Sunday's booking? Shall I cancel it?"),
 ("Maitre", "Como usted quiera. ¿La mantenemos?", "As you wish. Shall we keep it?"),
 ("Elena", "Sí, por favor. Así ya tenemos plan para otro día.", "Yes, please. That way we already have a plan for another day."),
 ("Maitre", "Perfecto. ¡Que tengan una buena noche!", "Perfect. Have a lovely evening!"),
], [["¿Tienen reserva?", "Do you have a booking? (formal, plural)"], ["A nombre de…", "In the name of…"], ["¡No puede ser!", "That can't be!"], ["Me he equivocado de día.", "I've got the wrong day."], ["Estamos completos.", "We're fully booked."], ["Como usted quiera.", "As you wish. (formal)"]]),
("En el bar de siempre", "Plan B at an old bar", "Camarero", [
 ("Camarero", "¡Buenas noches, chicos! Pasad, que fuera llueve mucho.", "Good evening, you two! Come in, it's pouring outside."),
 ("Elena", "Buenas noches. ¿Tiene una mesa para dos?", "Good evening. Have you got a table for two?"),
 ("Camarero", "Para vosotros, la mejor: la de la ventana. ¿Qué os pongo?", "For you, the best one: the one by the window. What can I get you?"),
 ("Elena", "Rubén dice que aquí hacen los mejores bocadillos de calamares de Madrid.", "Rubén says they make the best squid sandwiches in Madrid here."),
 ("Camarero", "¡Claro! Su abuelo venía aquí todos los domingos.", "Of course! His grandfather used to come here every Sunday."),
 ("Elena", "¡Qué bonito! Pues dos bocadillos de calamares, por favor.", "How lovely! Then two squid sandwiches, please."),
 ("Camarero", "¿Y para beber?", "And to drink?"),
 ("Elena", "Dos cañas, por favor.", "Two small beers, please."),
 ("Camarero", "Marchando. ¿Estáis celebrando algo?", "Coming right up. Are you celebrating something?"),
 ("Elena", "Es nuestra primera **cita**… y lo del restaurante no ha salido bien.", "It's our first date… and the restaurant didn't work out."),
 ("Camarero", "¡Pues eso lo arreglo yo! Os pongo una **vela**. Es San Valentín, ¿no?", "Well, I'll fix that! I'll put a candle on your table. It's Valentine's Day, isn't it?"),
 ("Elena", "¡Qué detalle! Muchas gracias.", "How thoughtful! Thank you so much."),
 ("Camarero", "De nada, guapa. Lo importante no es el sitio, sino la compañía.", "You're welcome, love. What matters isn't the place, it's the company."),
], [["¿Tiene una mesa para dos?", "Have you got a table for two? (formal)"], ["¿Qué os pongo?", "What can I get you? (to two or more people)"], ["¿Y para beber?", "And to drink?"], ["Marchando.", "Coming right up."], ["¿Estáis celebrando algo?", "Are you celebrating something?"], ["¡Qué detalle!", "How thoughtful!"]]),
]
S["bubbles"] = ["¡Qué corte!", "¡Estoy como un flan!"]
D = {
"elena": "Elena exactly as in her attached character sheet (32, light olive skin, centre-parted soft shoulder-length chestnut-brown bob with a slight wave and face-framing layers, warm brown/amber eyes of natural size, small gold stud earrings)",
"ruben": "Rubén exactly as in his attached character sheet (about 40, tall and athletic, short black hair greying at the temples, short neat beard, warm tan skin, brown eyes)",
"nuria": "Nuria exactly as in her attached character sheet (65, slim and athletic, short white pixie-cut hair, light skin with smile lines, blue-grey eyes, small pearl earrings)",
"maitre": "the restaurant waiter exactly as in his attached character sheet (about 30, slim, neat dark hair with a side parting, light skin, thin moustache, white shirt, black waistcoat, black bow tie)",
"camarero": "the old waiter exactly as in his attached character sheet (about 70, bald with white hair at the sides, round glasses, rosy cheeks, white waiter's jacket, black trousers)"}
S["D"] = D
S["sheetname"] = {"elena": "sheet-elena-ep14", "ruben": "sheet-ruben-ep14", "nuria": "sheet-nuria"}
S["sheets"] = [
("sheet-elena-ep14", "📎 Attach: your **sheet-elena-ep11** + `content/spinoffs/semana-01/style-refs/OFFICIAL-Elena-character-sheet-v1.webp`",
 "Create a character reference sheet of the woman in the attached images, keeping her exact face, hair, skin and build. Do not redesign her. " + STYLE +
 "\n\nCharacter: Elena, 32, light olive skin (not pale), warm brown/amber eyes of natural size, a centre-parted, soft, shoulder-length chestnut-brown bob with a slight wave and face-framing layers, small gold stud earrings, lively adult face. Training outfit: ivory long-sleeve sports top, light navy zip-up sports jacket, navy leggings, bright-blue trainers. Date outfit: emerald-green silky blouse, black high-waisted trousers, black ankle boots, small gold hoop earrings, a camel wool coat.\n\n"
 "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left in the date outfit; in the middle full body front in the training outfit, full body front in the date outfit, and full body three-quarter in the date outfit with the camel coat; on the right three small head close-ups (blushing red, nervous, laughing). Same face, hair and colours in every view."),
("sheet-ruben-ep14", "📎 Attach: your **sheet-ruben** from EP11",
 "Create a character reference sheet of the man in the attached image, keeping his exact face, hair, beard and build. Do not redesign him. " + STYLE +
 "\n\nCharacter: Rubén, a Madrid triathlon coach, about 40, tall and athletic, short black hair greying at the temples, short neat beard, warm tan skin, brown eyes of natural size, big warm smile. Coach outfit: red zip-up sports jacket, black sports shorts, grey trainers, a silver whistle on a cord. Date outfit: navy wool coat over a light-blue shirt, dark jeans, brown leather shoes.\n\n"
 "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left in the date outfit; in the middle full body front in the coach outfit, full body front and three-quarter in the date outfit; on the right three small head close-ups (shy and nervous, laughing, tender smile). Same face, hair and colours in every view."),
("sheet-nuria", "📎 Attach: your **sheet-nuria** from EP11 (if you have it, reuse it and skip this prompt)",
 "Create a character reference sheet of the woman in the attached image, keeping her exact face and hair. " + STYLE +
 "\n\nCharacter: Nuria, a retired Spanish woman of 65 who loves triathlons, slim and athletic, short white pixie-cut hair, light skin with smile lines, bright blue-grey eyes of natural size, small pearl earrings, a warm cheeky smile. Sports outfit: turquoise sports jacket, black leggings, pink trainers. Shopping outfit: lilac jumper, grey trousers, a long colourful scarf. (In pool scenes she wears a plain turquoise swimsuit and a white swim cap.)\n\n" + LAY.format("cheeky wink, laughing, proud")),
("sheet-maitre", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: a waiter at an elegant small Madrid restaurant, about 30, slim, neat dark hair with a side parting, light skin, thin moustache, dark eyes of natural size, polite apologetic smile. Outfit: white shirt, black waistcoat, black bow tie, black trousers, a long white apron.\n\n" + LAY.format("polite smile, checking a list, apologetic")),
("sheet-camarero", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: an old waiter at a traditional Madrid bar, about 70, short and round, bald with white hair at the sides, round glasses, rosy cheeks, twinkling brown eyes of natural size, a kind grandfatherly smile. Outfit: white waiter's jacket, black trousers, black shoes, a white cloth over his arm.\n\n" + LAY.format("welcoming smile, winking, chuckling")),
]
ET = "Elena wears her training outfit (ivory sports top, light navy sports jacket, navy leggings, bright-blue trainers)."
ED = "Elena wears her date outfit (emerald-green silky blouse, black trousers, gold hoop earrings) with her camel coat."
EDW = "Elena wears her date outfit (emerald-green blouse, black trousers, camel coat), her hair and clothes wet from the rain."
RC = "Rubén wears his coach outfit (red sports jacket, black shorts, whistle)."
RD = "Rubén wears his date outfit (navy wool coat, light-blue shirt, dark jeans)."
NS = "Nuria wears her turquoise sports jacket, black leggings and pink trainers."
NSH = "Nuria wears her shopping outfit (lilac jumper, grey trousers, colourful scarf)."
NP = "Nuria wears a plain turquoise swimsuit and a white swim cap."
S["main_scenes"] = [
("scene-01 · An invitation", ["elena", "ruben"], ET + " " + RC, "Scene: a running path in the Retiro park, Madrid, on a cold sunny February morning, bare trees, other runners softly out of focus. Elena, out of breath after running, hands on her knees; Rubén stands in front of her, rubbing the back of his neck, smiling shyly, asking her something."),
("scene-02 · Nuria saw everything", ["elena", "nuria"], ET + " " + NS, "Scene: the same Retiro park path. Elena, bright red in the face, covers her cheeks with both hands; Nuria beside her winks and laughs cheekily, pointing at Rubén who walks away, softly out of focus in the background."),
("scene-03 · What shall I wear?", ["elena", "nuria"], "Elena wears an emerald-green silky blouse and black trousers. " + NSH, "Scene: a bright Madrid clothes shop with rails of clothes (no logos, no writing), a big mirror. Elena turns in front of the mirror in the green blouse, smiling, pleased; Nuria sits on a little stool holding a red dress on a hanger, giving two thumbs up."),
("scene-04 · Booking a table", ["elena"], "Elena wears a cosy grey jumper and jeans.", "Scene: Elena's Madrid living room in the evening, warm lamp light. Elena sits on the sofa with her phone to her ear (blank screen) and a notebook on her lap, a pen in her mouth, looking frustrated and hopeful at the same time."),
("scene-05 · Rain on the big night", ["elena"], EDW, "Scene: the Plaza Mayor in Madrid at night in heavy rain, red-brown buildings with balconies, wet cobblestones reflecting warm lights, the bronze statue of a king on a horse in the centre. Elena runs across the square without an umbrella, soaking wet, holding her coat over her head, a comic dismayed face."),
("scene-06 · Yellow tulips", ["elena", "ruben"], EDW + " " + RD, "Scene: under the arches of the Plaza Mayor at night, rain falling behind them. Rubén holds a big dark umbrella and offers Elena a bunch of yellow tulips, laughing kindly; Elena, wet hair, laughs too, surprised and touched."),
("scene-07 · The wrong day", ["elena", "ruben", "maitre"], ED + " " + RD, "Scene: the entrance of a small elegant Madrid restaurant, candles on the tables, couples dining softly out of focus. The waiter looks at a booking book (no readable writing) and shrugs apologetically; Elena covers her face with one hand, embarrassed; Rubén smiles calmly beside her."),
("scene-08 · Plan B", ["elena", "ruben", "camarero"], ED + " " + RD, "Scene: a small, old traditional Madrid bar, tiled walls, a wooden bar, old photos on the wall (no readable writing), warm light. Elena and Rubén sit at a little table by the window with two squid sandwiches and two small glasses of beer; the old waiter places a lit candle between them with a kind smile."),
("scene-09 · Talking for hours", ["elena", "ruben"], ED + " " + RD, "Scene: close-up of the little table in the old bar, late at night, the candle burnt down low, empty plates. Elena and Rubén lean towards each other, talking and laughing, relaxed and happy, rain on the window behind them."),
("scene-10 · A walk to the Royal Palace", ["elena", "ruben"], ED + " " + RD, "Scene: the square in front of the Royal Palace of Madrid at night after the rain, wet stones shining, the illuminated white palace behind them. Elena and Rubén stand close under his closed umbrella; Rubén gently kisses her on the cheek and Elena blushes bright red, smiling."),
("scene-11 · Monday at the pool", ["elena", "nuria"], "Elena wears her swim outfit (plain navy swimsuit, navy swim cap, goggles pushed up on her forehead), face clearly visible. " + NP, "Scene: the municipal indoor swimming pool early in the morning, dark winter sky through the big windows, blue water and lane ropes. Elena tells a story with her hands, beaming; Nuria laughs so hard that she nearly slips off the edge of the pool."),
("scene-12 · A second date", ["elena", "ruben"], "Elena wears her swim outfit (plain navy swimsuit, navy swim cap, goggles pushed up on her forehead), face clearly visible. " + RC, "Scene: the indoor pool. Rubén stands at the poolside with his whistle, giving instructions to the swimmers, and secretly winks at Elena; Elena, in the water at the edge of the pool, smiles back happily."),
]
S["thumb_outfit"] = EDW
S["thumb_body"] = "YouTube thumbnail art: Elena on the RIGHT, face large and close to the camera, blushing bright red and smiling shyly, holding a bunch of yellow tulips, raindrops in her hair. Behind her, softly out of focus, the Plaza Mayor of Madrid at night in the rain, with warm lights reflecting on the wet ground and a man holding a big umbrella. Leave the left half calm and empty for a title added later."
S["prompts_head"] = """# EP14 MAIN · Mi primera cita (Elena) · Gemini prompts

Story: Valentine's Day 2027. Elena's coach Rubén invites her to dinner; she books the wrong day, it pours with rain, and plan B in an old bar turns out perfect. A2–B1. Publishes Sun 14 Feb 2027.
Make the 5 character sheets FIRST, then attach them to the scenes as marked (📎). Elena, Rubén and Nuria come from EP11: attach your EP11 sheets so they look the same. Upload order: sheets → scene-01 … scene-12 → thumb-art. Full-size originals, 16:9. The spin-off (Mon 15 Feb) uses the same sheets.
"""
S["spin_prompts_head"] = """# Spin-off EP14 · Conversaciones de San Valentín · Gemini prompts

Use the **same 5 character sheets as EP14 Main** (sheet-elena-ep14, sheet-ruben-ep14, sheet-nuria, sheet-maitre, sheet-camarero); their prompts are in `content/sunday/ep14/GEMINI_PROMPTS.md`. If you start a new Gemini chat, make them again first.
In every scene Elena is on the LEFT and the other person on the RIGHT, both from the waist up, so the speech bubbles fit. Send the images back labelled 01A … 04B. No thumbnail prompt: conversation videos use thumbnail B (speech bubbles on the EP14 thumb-art). Publishes Mon 15 Feb 2027.
"""
S["spin_scenes"] = [
("01A", "Rubén's invitation (wide)", "ruben", ET + " " + RC, "Scene: a running path in the Retiro park, Madrid, on a sunny February morning, bare trees, runners softly out of focus. Elena on the LEFT, out of breath and smiling; Rubén on the RIGHT, facing her, rubbing the back of his neck shyly. Both from the waist up, faces in the upper half of the frame."),
("01B", "Rubén's invitation (closer)", "ruben", ET + " " + RC, "Scene: closer shot on the Retiro path. Elena on the LEFT, blushing, surprised and happy, one hand on her cheek; Rubén on the RIGHT, smiling hopefully. Both from the waist up, faces in the upper half."),
("02A", "Clothes shop (wide)", "nuria", "Elena wears an emerald-green silky blouse and black trousers. " + NSH, "Scene: a bright Madrid clothes shop, rails of clothes (no logos, no writing), a big mirror behind. Elena on the LEFT holding a red dress on a hanger against herself, unsure; Nuria on the RIGHT holding out a green blouse, encouraging. Both from the waist up, faces in the upper half."),
("02B", "Clothes shop (closer)", "nuria", "Elena wears an emerald-green silky blouse and black trousers. " + NSH, "Scene: closer shot in the clothes shop. Elena on the LEFT in the green blouse, hands on her cheeks, blushing and laughing; Nuria on the RIGHT winking and giving a thumbs up. Both from the waist up, faces in the upper half."),
("03A", "Restaurant (wide)", "maitre", ED, "Scene: the entrance of a small elegant Madrid restaurant at night, candles on the tables, couples dining softly out of focus. Elena on the LEFT, smiling hopefully; the waiter on the RIGHT behind a small wooden stand, checking a booking book (no readable writing). Both from the waist up, faces in the upper half."),
("03B", "Restaurant (closer)", "maitre", ED, "Scene: closer shot at the restaurant entrance. Elena on the LEFT covering her face with one hand, embarrassed; the waiter on the RIGHT with an apologetic smile, hands open. Both from the waist up, faces in the upper half."),
("04A", "The old bar (wide)", "camarero", ED, "Scene: a small, old traditional Madrid bar, tiled walls, a wooden bar, old photos on the wall (no readable writing), rain on the window. Elena on the LEFT at a little table by the window; the old waiter on the RIGHT standing beside the table, welcoming her with open arms. Both from the waist up, faces in the upper half."),
("04B", "The old bar (closer)", "camarero", ED, "Scene: closer shot in the old bar. Elena on the LEFT, touched and smiling, hand on her heart; the old waiter on the RIGHT placing a lit candle on the table, winking. Both from the waist up, faces in the upper half."),
]
build(S)
