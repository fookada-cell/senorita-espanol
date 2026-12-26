import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from epgen import build, STYLE, LAY
S = {}
S["ep"] = "ep13"; S["week"] = "semana-13"; S["main"] = "Marina"; S["cfg_from"] = "ep11"
S["voice_names"] = {"es": "Cristina (Marina)", "en": "Daniel"}
S["slug"] = "Senorita-SUNDAY-EP13-mi-primer-carnaval-de-cadiz-full-video-subtitled-1080p-v3"
S["slang"] = {"S01": "05", "S02": "03", "S03": "11"}
S["scenes"] = [
("01", "A phone call from Laura", [
 ("Hola, soy Marina. Tengo veintisiete años y vivo en Madrid.", "Hi, I'm Marina. I'm twenty-seven and I live in Madrid."),
 ("Un día de enero, mi amiga Laura me llama por teléfono muy contenta.", "One day in January, my friend Laura calls me, very excited."),
 ("«Marina, ¿quieres venir conmigo al Carnaval de Cádiz? Mi prima Rocío vive allí».", "\"Marina, do you want to come with me to the Cádiz Carnival? My cousin Rocío lives there.\""),
 ("Nunca he estado en Cádiz, pero todo el mundo dice que su carnaval es el más divertido de España.", "I've never been to Cádiz, but everyone says its carnival is the most fun in Spain."),
 ("«¡Claro que sí!», le contesto. «Pero… ¿de qué nos vamos a disfrazar?».", "\"Of course!\" I answer. \"But… what are we going to dress up as?\""),
]),
("02", "At the fabric shop", [
 ("Laura tiene una idea: «¡Vamos a disfrazarnos de piratas! Cádiz es una ciudad de mar».", "Laura has an idea: \"Let's dress up as pirates! Cádiz is a city by the sea.\""),
 ("El sábado vamos a una tienda de telas en el centro de Madrid.", "On Saturday we go to a fabric shop in the centre of Madrid."),
 ("La dependienta nos pregunta: «¿Cuántos metros necesitan?».", "The shop assistant asks us: \"How many metres do you need?\""),
 ("Compramos tela negra, dos pañuelos rojos y unos botones dorados.", "We buy black fabric, two red headscarves and some gold buttons."),
 ("También compramos dos parches para el ojo. ¡Ya parecemos piratas de verdad!", "We also buy two eye patches. We already look like real pirates!"),
]),
("03", "Sewing the costumes", [
 ("Por la noche, cosemos los disfraces en mi casa con la máquina de coser de Laura.", "In the evening we sew the costumes at my place with Laura's sewing machine."),
 ("Yo sé cocinar muy bien, pero coser… ¡no tanto!", "I can cook very well, but sew… not so much!"),
 ("Mi primera chaqueta tiene una manga más larga que la otra.", "My first jacket has one sleeve longer than the other."),
 ("Laura se ríe tanto que llora: «¡Me parto contigo, Marina!».", "Laura laughs so much that she cries: \"You crack me up, Marina!\""),
 ("A las dos de la mañana, por fin, los disfraces están terminados.", "At two in the morning, at last, the costumes are finished."),
]),
("04", "On the train", [
 ("El viernes cogemos el tren a Cádiz. El viaje dura más de cuatro horas.", "On Friday we take the train to Cádiz. The journey takes more than four hours."),
 ("En el tren hay mucha gente disfrazada: payasos, astronautas, ¡y hasta un grupo de flamencas con barba!", "On the train there are lots of people in costume: clowns, astronauts, and even a group of flamenco dancers with beards!"),
 ("Laura y yo hacemos planes: «Cuando lleguemos, vamos a dejar las maletas en casa de Rocío».", "Laura and I make plans: \"When we arrive, we're going to leave our suitcases at Rocío's.\""),
 ("«Y si nos perdemos, quedamos delante de la catedral», dice Laura.", "\"And if we get lost, we'll meet in front of the cathedral,\" Laura says."),
 ("Yo pienso: «¿Perdernos? ¡Qué exagerada!».", "I think: \"Get lost? She's so dramatic!\""),
]),
("05", "Welcome to Cádiz", [
 ("Cuando llegamos a Cádiz, el cielo está azul y el mar brilla por todas partes.", "When we arrive in Cádiz, the sky is blue and the sea shines everywhere."),
 ("Rocío nos espera en la estación. Es simpatiquísima y habla muy rápido.", "Rocío is waiting for us at the station. She's really lovely and she talks very fast."),
 ("Cuando nos ve con los disfraces, nos dice: «¡Qué arte tenéis, chiquillas!».", "When she sees us in our costumes, she says: \"You've got such style, girls!\""),
 ("Laura me explica que en Andalucía «tener arte» significa tener gracia y estilo.", "Laura explains that in Andalusia \"tener arte\" means having charm and style."),
 ("Dejamos las maletas en su casa y salimos a la calle.", "We leave our suitcases at her house and go out into the street."),
]),
("06", "The chirigotas", [
 ("Las calles están llenas de gente disfrazada, música y risas.", "The streets are full of people in costume, music and laughter."),
 ("En cada plaza, un grupo canta canciones muy graciosas. Se llaman chirigotas.", "In every square, a group sings very funny songs. They're called chirigotas."),
 ("Las chirigotas cantan sobre política, fútbol y la vida de todos los días.", "The chirigotas sing about politics, football and everyday life."),
 ("Yo no entiendo todas las palabras, porque los gaditanos hablan muy rápido.", "I don't understand every word, because people from Cádiz speak very fast."),
 ("Pero Rocío me explica los chistes y me río muchísimo.", "But Rocío explains the jokes to me and I laugh a lot."),
]),
("07", "Fried fish in a paper cone", [
 ("A las tres tenemos hambre y vamos a una freiduría, una tienda de pescado frito.", "At three we're hungry and we go to a freiduría, a fried-fish shop."),
 ("Rocío pide para las tres: «Un cuarto de chocos, uno de boquerones y tortillitas de camarones».", "Rocío orders for the three of us: \"A quarter of cuttlefish, one of anchovies and shrimp fritters.\""),
 ("El pescado viene en un cucurucho de papel, y comemos de pie en la calle.", "The fish comes in a paper cone, and we eat standing up in the street."),
 ("Las tortillitas de camarones están crujientes y deliciosas.", "The shrimp fritters are crispy and delicious."),
 ("Como soy cocinera, le pregunto al dueño por la receta, pero él solo sonríe: «¡Eso es un secreto!».", "As I'm a cook, I ask the owner for the recipe, but he just smiles: \"That's a secret!\""),
]),
("08", "Lost in the crowd", [
 ("Por la noche, hay todavía más gente en las calles. ¡Casi no podemos andar!", "At night there are even more people in the streets. We can hardly walk!"),
 ("Me paro un momento para ver una chirigota y, cuando me doy la vuelta, Laura y Rocío ya no están.", "I stop for a moment to watch a chirigota and, when I turn around, Laura and Rocío are gone."),
 ("Las busco por todas partes, pero solo veo piratas… ¡y ninguno es Laura!", "I look for them everywhere, but I only see pirates… and none of them is Laura!"),
 ("Intento llamarlas, pero mi móvil no tiene batería.", "I try to call them, but my phone has no battery."),
 ("Estoy sola, en una ciudad que no conozco, disfrazada de pirata. ¡Qué situación!", "I'm alone, in a city I don't know, dressed as a pirate. What a situation!"),
]),
("09", "Asking for help", [
 ("Entonces veo a una policía local y me acerco a ella.", "Then I see a local police officer and I go up to her."),
 ("«Perdone, ¿me puede ayudar? He perdido a mis amigas y no tengo batería».", "\"Excuse me, can you help me? I've lost my friends and my battery is dead.\""),
 ("«Tranquila. ¿Tienen un punto de encuentro?», me pregunta.", "\"Don't worry. Do you have a meeting point?\" she asks me."),
 ("¡Claro! Recuerdo las palabras de Laura en el tren: «Si nos perdemos, quedamos delante de la catedral».", "Of course! I remember Laura's words on the train: \"If we get lost, we'll meet in front of the cathedral.\""),
 ("La policía me explica el camino: «Siga recto por esta calle y gire a la izquierda en la plaza».", "The officer explains the way: \"Go straight along this street and turn left at the square.\""),
]),
("10", "At the cathedral", [
 ("Camino rápido entre la gente hasta la plaza de la Catedral.", "I walk quickly through the crowd to the Cathedral square."),
 ("La catedral es enorme y tiene una cúpula dorada que brilla con las luces de la noche.", "The cathedral is huge and it has a golden dome that shines in the night lights."),
 ("Y allí, delante de la puerta, están Laura y Rocío, muy preocupadas.", "And there, in front of the door, are Laura and Rocío, very worried."),
 ("Laura corre hacia mí y me abraza: «¡Marina! ¡Menos mal que te has acordado del plan!».", "Laura runs to me and hugs me: \"Marina! Thank goodness you remembered the plan!\""),
 ("«¡Nunca más diré que eres una exagerada!», le contesto, y las tres nos reímos.", "\"I'll never say you're dramatic again!\" I answer, and the three of us laugh."),
]),
("11", "A song about us", [
 ("Después, cantamos y bailamos con la gente en la plaza hasta muy tarde.", "Afterwards, we sing and dance with the people in the square until very late."),
 ("Una chirigota canta una canción sobre los turistas de Madrid… ¡sobre nosotras!", "A chirigota sings a song about tourists from Madrid… about us!"),
 ("Todo el mundo se ríe, y nosotras también.", "Everyone laughs, and so do we."),
 ("«¡Qué pasada!», le digo a Rocío. «Nunca he visto una fiesta como esta».", "\"This is amazing!\" I say to Rocío. \"I've never seen a party like this.\""),
 ("Rocío sonríe: «Esto es Cádiz, chiquilla. Aquí todo se hace con humor».", "Rocío smiles: \"This is Cádiz, girl. Here everything is done with humour.\""),
]),
("12", "Sunset at La Caleta", [
 ("El domingo por la tarde, paseamos por la playa de La Caleta antes de volver a Madrid.", "On Sunday afternoon, we walk along La Caleta beach before going back to Madrid."),
 ("El sol se pone sobre el mar y el cielo está naranja y rosa.", "The sun sets over the sea and the sky is orange and pink."),
 ("Estoy cansada, pero muy feliz. He aprendido mucho: sobre Cádiz, sobre el carnaval… y sobre coser.", "I'm tired, but very happy. I've learnt a lot: about Cádiz, about the carnival… and about sewing."),
 ("Le digo a Laura: «El año que viene volvemos, ¿vale? Y esta vez, yo cocino y tú coses».", "I say to Laura: \"We're coming back next year, OK? And this time, I'll cook and you sew.\""),
 ("Laura se ríe: «¡Vale! Pero esta vez, ¡con el móvil cargado!».", "Laura laughs: \"OK! But this time, with your phone charged!\""),
]),
]
S["host"] = {
 "M001": "Welcome! Marina is back, and this week she goes to the most famous carnival in Spain: the Carnival of Cádiz! Costumes, funny songs and fried fish. Three steps: listen with Spanish subtitles, then with the English translation, then at natural speed with no subtitles. Let's start!",
 "M008": "Thanks for listening. Tell me in the comments: what would you dress up as for carnival?",
 "M009": "Subscribe, so you do not miss Marina's next story."}
S["Q"] = [("¿Quién invita a Marina al Carnaval de Cádiz, y de qué se disfrazan?", "Who invites Marina to the Cádiz Carnival, and what do they dress up as?"),
 ("¿Qué hace Marina cuando se pierde?", "What does Marina do when she gets lost?"),
 ("¿Te gustaría ir al Carnaval de Cádiz? ¿De qué te disfrazarías?", "Would you like to go to the Cádiz Carnival? What would you dress up as?")]
S["S"] = [("¡Qué arte!", "\"Qué arte\" is very Andalusian. \"Tener arte\" means having charm, style and grace. You say it to someone who dances, dresses or talks with style.", 23),
 ("¡Me parto!", "\"Me parto\", or \"me parto de risa\", means \"I'm cracking up\": I'm laughing so much. \"Me parto contigo\" means \"you crack me up\".", 14),
 ("¡Qué pasada!", "\"Qué pasada\" means \"How amazing!\" or \"This is incredible!\". You hear it all the time in Spain, especially from young people.", 54)]
S["V"] = [("el carnaval", "the carnival"), ("disfrazarse de", "to dress up as"), ("el disfraz", "the costume"), ("la tela", "the fabric"),
 ("coser", "to sew"), ("la manga", "the sleeve"), ("el pañuelo", "the headscarf, the scarf"), ("la chirigota", "a funny singing group at the Cádiz Carnival"),
 ("gracioso", "funny"), ("el chiste", "the joke"), ("la freiduría", "a fried-fish shop"), ("crujiente", "crispy"),
 ("perderse", "to get lost"), ("quedar", "to arrange to meet"), ("el punto de encuentro", "the meeting point"), ("la batería", "the (phone) battery")]
S["approval_head"] = """# EP13 · Mi primer Carnaval de Cádiz (My First Cádiz Carnival) · Marina · for approval

**Publishes:** Sun 7 Feb 2027 (story) · Mon 8 Feb 2027 (conversations), carnival weekend · **Level:** A2–B1 · **Voices:** Cristina reads Marina's Spanish, Daniel hosts in English (as in EP10).
**Characters:** Marina (27, EP04–EP06, EP10) · Laura (her friend, EP04–EP06, EP10) · Rocío, Laura's cousin in Cádiz (~35) · a fabric-shop assistant · the owner of a freiduría · a local police officer
**Grammar in this story:** present tense story with **ir a + infinitive** and **cuando + subjunctive** (*cuando lleguemos*) · **si + present** (*si nos perdemos, quedamos…*) · **pretérito perfecto** (*nunca he estado, he aprendido, te has acordado*) · **se impersonal** (*todo se hace con humor*) · formal imperative (*siga recto, gire*) · future (*nunca más diré*) · *quedar*, *disfrazarse de*, *acordarse de*"""
S["approval_spin"] = "**Spin-off (Mon 8 Feb):** `content/spinoffs/semana-13/PRODUCTION_PACK.md`: 4 conversations: buying fabric (usted) · making plans on the train with Laura · ordering at the freiduría · asking a police officer for help (usted)."
S["pack_head"] = """# Spin-off · EP13 · *Mi primer Carnaval de Cádiz*: Conversaciones

**Main video:** SUNDAY EP13 (Marina at the Cádiz Carnival), Sun 7 Feb 2027 · **Spin-off:** Mon 8 Feb 2027 · **A2–B1** · Spanish from Spain
**Main character: MARINA** (EP04–EP06, EP10). `main_speaker: "Marina"`. Thumbnail B only (speech bubbles).
**Voices (proposed):** Marina = Cristina `dNjJKg63Fr5AXwIdkATa` · Dependienta = Lydia `SDVJaMLoJa7wc3s2sn7d` · Laura = `F85f2z6OiMoDXtGx8TxR` (EP06, EP10) · Freidor = Pablo `dabBScGPxrhZRE621vIm` · Policia = Sofía `1eHrpOW5l98cxiSRjbzJ` · openings = Daniel (English). eleven_v4, slowed 0.7×.
**Grammar in the conversations:** usted (fabric shop, police) vs tú (Laura, the freiduría) · *¿A cuánto está…?* · conditional (*yo compraría*) · *ir a* + infinitive and *cuando* + subjunctive (*cuando lleguemos*) · *si nos perdemos, quedamos…* · *se* impersonal (*¿cómo se piden?*) · *póngame* · formal imperative (*siga recto, gire a la izquierda*)"""
S["conv"] = [
("En la tienda de telas", "Buying fabric for costumes", "Dependienta", [
 ("Dependienta", "Buenas tardes. ¿Qué está buscando?", "Good afternoon. What are you looking for?"),
 ("Marina", "Buenas tardes. Necesito tela para dos **disfraces** de pirata.", "Good afternoon. I need fabric for two pirate costumes."),
 ("Dependienta", "¡Qué divertido! ¿Es para el **carnaval**?", "How fun! Is it for carnival?"),
 ("Marina", "Sí, voy al Carnaval de Cádiz con una amiga.", "Yes, I'm going to the Cádiz Carnival with a friend."),
 ("Dependienta", "¡Qué suerte! Para piratas, esta **tela** negra es perfecta.", "Lucky you! For pirates, this black fabric is perfect."),
 ("Marina", "Me gusta. ¿A cuánto está el metro?", "I like it. How much is it per metre?"),
 ("Dependienta", "A seis euros. ¿Cuántos metros necesita?", "Six euros. How many metres do you need?"),
 ("Marina", "No estoy segura… ¿Cuántos me recomienda para dos chaquetas?", "I'm not sure… How many do you recommend for two jackets?"),
 ("Dependienta", "Yo compraría cuatro metros, por si acaso.", "I'd buy four metres, just in case."),
 ("Marina", "Vale, cuatro. ¿Tiene también **pañuelos** rojos?", "OK, four. Do you have red headscarves too?"),
 ("Dependienta", "Sí, aquí están. Y estos botones dorados quedan muy bien con el negro.", "Yes, here they are. And these gold buttons look great with black."),
 ("Marina", "¡Perfecto! Me los llevo. ¿Cuánto le debo?", "Perfect! I'll take them. How much do I owe you?"),
 ("Dependienta", "Son treinta y cinco euros. ¡Y a disfrutar del carnaval!", "That's thirty-five euros. And enjoy the carnival!"),
], [["¿Qué está buscando?", "What are you looking for? (formal)"], ["¿A cuánto está el metro?", "How much is it per metre?"], ["¿Cuántos metros necesita?", "How many metres do you need? (formal)"], ["Yo compraría cuatro, por si acaso.", "I'd buy four, just in case."], ["Quedan muy bien.", "They look great."], ["¿Cuánto le debo?", "How much do I owe you? (formal)"]]),
("En el tren", "Making plans on the train", "Laura", [
 ("Laura", "¡Mira, Marina! Todo el tren va **disfrazado**.", "Look, Marina! The whole train is in costume."),
 ("Marina", "¡Es verdad! Hay un grupo de flamencas con barba. ¡Me parto!", "It's true! There's a group of flamenco dancers with beards. I'm cracking up!"),
 ("Laura", "Oye, ¿qué vamos a hacer cuando lleguemos?", "Hey, what are we going to do when we arrive?"),
 ("Marina", "Primero vamos a dejar las maletas en casa de tu prima, ¿no?", "First we're going to leave our cases at your cousin's, right?"),
 ("Laura", "Sí. Rocío nos espera en la estación a las cuatro.", "Yes. Rocío is meeting us at the station at four."),
 ("Marina", "¿Y después? ¿Adónde vamos?", "And then? Where are we going?"),
 ("Laura", "Al centro, a ver las **chirigotas**. Cantan canciones muy **graciosas**.", "To the centre, to see the chirigotas. They sing really funny songs."),
 ("Marina", "¿Las voy a entender? Dicen que en Cádiz hablan muy rápido.", "Will I understand them? They say people in Cádiz speak very fast."),
 ("Laura", "No todo, pero Rocío te explica los **chistes**.", "Not everything, but Rocío will explain the jokes to you."),
 ("Marina", "¡Genial! ¿Y dónde comemos?", "Great! And where do we eat?"),
 ("Laura", "En una **freiduría**. Pero escucha: si nos perdemos, **quedamos** delante de la catedral.", "At a freiduría. But listen: if we get lost, we meet in front of the cathedral."),
 ("Marina", "¿Perdernos? ¡Qué exagerada eres!", "Get lost? You're so dramatic!"),
 ("Laura", "Tú hazme caso. ¡Va a haber muchísima gente!", "Just listen to me. There are going to be loads of people!"),
], [["¿Qué vamos a hacer cuando lleguemos?", "What are we going to do when we arrive?"], ["Nos espera en la estación.", "She's meeting us at the station."], ["¿Adónde vamos?", "Where are we going?"], ["Si nos perdemos…", "If we get lost…"], ["Quedamos delante de la catedral.", "We'll meet in front of the cathedral."], ["¡Qué exagerada eres!", "You're so dramatic!"]]),
("En la freiduría", "Ordering fried fish", "Freidor", [
 ("Freidor", "¡Buenas! ¿Qué te pongo, guapa?", "Hi there! What can I get you, love?"),
 ("Marina", "Hola. Es la primera vez que vengo a una **freiduría**. ¿Qué me recomienda?", "Hello. It's my first time at a freiduría. What do you recommend?"),
 ("Freidor", "Las tortillitas de camarones. ¡Son las mejores de Cádiz!", "The shrimp fritters. They're the best in Cádiz!"),
 ("Marina", "Vale, pues tortillitas para tres. ¿Y cómo se piden los chocos?", "OK, fritters for three, then. And how do you order the cuttlefish?"),
 ("Freidor", "Por peso: un cuarto, medio kilo…", "By weight: a quarter, half a kilo…"),
 ("Marina", "Pues póngame un cuarto de chocos y otro de boquerones.", "Then give me a quarter of cuttlefish and another of anchovies."),
 ("Freidor", "Muy bien. ¿Para comer aquí o para llevar?", "Very good. To eat here or to take away?"),
 ("Marina", "Para llevar. Vamos a comer en la calle, con la música.", "To take away. We're going to eat in the street, with the music."),
 ("Freidor", "Así se hace. Aquí lo tienes, en su cucurucho.", "That's the way to do it. Here you are, in its paper cone."),
 ("Marina", "¡Huele de maravilla! ¡Y qué **crujiente**!", "It smells wonderful! And it's so crispy!"),
 ("Freidor", "¿Te gusta? ¿Eres cocinera?", "Do you like it? Are you a cook?"),
 ("Marina", "Sí, en Madrid. ¿Me dice el secreto de las tortillitas?", "Yes, in Madrid. Will you tell me the secret of the fritters?"),
 ("Freidor", "¡Ay, no, eso es un secreto de familia! Son doce euros.", "Oh no, that's a family secret! That's twelve euros."),
], [["¿Qué me recomienda?", "What do you recommend? (formal)"], ["¿Cómo se piden?", "How do you order them?"], ["Póngame un cuarto de…", "Give me a quarter (kilo) of…"], ["¿Para comer aquí o para llevar?", "To eat here or to take away?"], ["¡Huele de maravilla!", "It smells wonderful!"], ["Es un secreto de familia.", "It's a family secret."]]),
("Pidiendo ayuda", "Asking a police officer for help", "Policia", [
 ("Marina", "Perdone, ¿me puede ayudar?", "Excuse me, can you help me?"),
 ("Policia", "Claro. ¿Qué ocurre?", "Of course. What's wrong?"),
 ("Marina", "He **perdido** a mis amigas y mi móvil no tiene **batería**.", "I've lost my friends and my phone has no battery."),
 ("Policia", "Tranquila, esta noche pasa mucho. ¿Cómo son sus amigas?", "Don't worry, it happens a lot tonight. What do your friends look like?"),
 ("Marina", "Van disfrazadas de piratas, como yo.", "They're dressed as pirates, like me."),
 ("Policia", "¡Uf! Esta noche hay cientos de piratas en Cádiz.", "Phew! There are hundreds of pirates in Cádiz tonight."),
 ("Marina", "Ya lo sé… ¡Qué situación!", "I know… What a situation!"),
 ("Policia", "¿Tienen un **punto de encuentro**?", "Do you have a meeting point?"),
 ("Marina", "¡Sí! La catedral. ¿Cómo llego desde aquí?", "Yes! The cathedral. How do I get there from here?"),
 ("Policia", "Está cerca. Siga recto por esta calle y gire a la izquierda en la plaza.", "It's close. Go straight along this street and turn left at the square."),
 ("Marina", "Recto y a la izquierda. ¿Está lejos?", "Straight on and to the left. Is it far?"),
 ("Policia", "No, a cinco minutos andando. Verá la cúpula dorada.", "No, five minutes' walk. You'll see the golden dome."),
 ("Marina", "¡Muchísimas gracias! Es usted muy amable.", "Thank you so much! You're very kind."),
], [["¿Me puede ayudar?", "Can you help me? (formal)"], ["He perdido a mis amigas.", "I've lost my friends."], ["Mi móvil no tiene batería.", "My phone has no battery."], ["¿Tienen un punto de encuentro?", "Do you have a meeting point?"], ["Siga recto y gire a la izquierda.", "Go straight on and turn left. (formal)"], ["Es usted muy amable.", "You're very kind. (formal)"]]),
]
S["bubbles"] = ["¡Qué arte!", "¡Me parto!"]
D = {
"marina": "Marina exactly as in her attached character sheet (27, slim, long wavy dark-brown hair in a loose low ponytail, light warm skin, warm brown eyes of natural size, small silver hoop earrings)",
"laura": "Laura exactly as in her attached character sheet (about 30, short curly black hair, warm medium-tan skin, brown eyes of natural size, friendly wide smile)",
"rocio": "Rocío exactly as in her attached character sheet (about 35, long dark curly hair in a high ponytail, olive skin, big dark eyes of natural size, red lipstick, sailor costume: navy-and-white striped top, white sailor hat, red neckerchief, white trousers)",
"dependienta": "the shop assistant exactly as in her attached character sheet (about 65, grey hair in a neat bun, glasses on a chain, a tape measure around her neck, burgundy cardigan over a white blouse)",
"freidor": "the freiduría owner exactly as in his attached character sheet (about 60, short grey beard, tanned skin, white cap, white apron over a light-blue shirt)",
"policia": "the police officer exactly as in her attached character sheet (about 40, dark hair in a low bun, light-olive skin, plain navy-blue uniform jacket with no text or badges, navy cap)"}
S["D"] = D
S["sheetname"] = {"marina": "sheet-marina-ep13", "laura": "sheet-laura-ep13"}
MP = "Pirate costume: black pirate jacket with gold buttons (the right sleeve a little longer than the left), white loose shirt, red headscarf tied over her hair with her ponytail showing, black eye patch pushed up on her forehead so both eyes are visible, black trousers, brown boots"
LP = "Pirate costume: black waistcoat with gold buttons over a red-and-white striped top, red headscarf over her curly hair, black eye patch pushed up on her forehead so both eyes are visible, black trousers, brown boots"
S["sheets"] = [
("sheet-marina-ep13", "📎 Attach: `content/sunday/style-refs/OFFICIAL-Marina-Laura-kitchen.jpg` + 1 image of Marina from EP10 (e.g. your sheet-marina-ep10)",
 "Create a character reference sheet of the woman in the attached images (the woman with the long dark hair), keeping her exact face, hair and build. Do not redesign her. " + STYLE +
 "\n\nCharacter: Marina, 27, slim, long wavy dark-brown hair in a loose low ponytail with a few strands framing her face, light warm skin, warm brown eyes of natural size, small silver hoop earrings, gentle smile. Everyday outfit: rust-red button-up shirt with rolled sleeves, dark jeans, brown ankle boots, a camel coat. " + MP + ".\n\n"
 "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left; in the middle full body front view in the everyday outfit, full body front and three-quarter in the pirate costume; on the right three small head close-ups (laughing, lost and worried, amazed). Same face, hair and colours in every view."),
("sheet-laura-ep13", "📎 Attach: `content/sunday/style-refs/OFFICIAL-EP04-Laura-short-curly.png` + `content/sunday/style-refs/sheet-laura.jpg` (or your sheet-laura-ep10)",
 "Create a character reference sheet of the woman with short curly black hair in the attached images, keeping her exact face, hair and build. Do not redesign her. " + STYLE +
 "\n\nCharacter: Laura, about 30, short curly black hair, warm medium-tan skin, brown eyes of natural size, friendly wide smile. Everyday outfit: muted sage-green blouse with rolled sleeves, dark jeans, white trainers, a denim jacket. " + LP + ".\n\n"
 "Layout, 16:9, plain warm cream background, no scenery: a large head-and-shoulders portrait on the left; in the middle full body front view in the everyday outfit, full body front and three-quarter in the pirate costume; on the right three small head close-ups (crying with laughter, worried, hugging joy). Same face, hair and colours in every view."),
("sheet-rocio", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: Rocío, a cheerful woman from Cádiz, about 35, long dark curly hair in a high ponytail, olive skin, big dark eyes of natural size, red lipstick, an expressive laughing face. Carnival costume: navy-and-white striped sailor top, white sailor hat, red neckerchief, white trousers, white trainers.\n\n" + LAY.format("laughing, explaining with her hands, singing")),
("sheet-dependienta", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: a Spanish fabric-shop assistant, about 65, grey hair in a neat bun, light skin, kind blue eyes of natural size, reading glasses on a chain, a yellow tape measure around her neck. Outfit: burgundy cardigan over a white blouse, grey skirt, comfortable black shoes.\n\n" + LAY.format("helpful smile, measuring, amused")),
("sheet-freidor", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: the owner of a fried-fish shop in Cádiz, about 60, stocky, short grey beard, tanned skin, laughing brown eyes of natural size. Outfit: white cap, white apron over a light-blue short-sleeved shirt, dark trousers.\n\n" + LAY.format("cheeky grin, winking, proud")),
("sheet-policia", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: a Spanish local police officer, a woman of about 40, dark hair in a low bun, light-olive skin, calm brown eyes of natural size, kind but serious face. Outfit: plain navy-blue uniform jacket with a thin reflective stripe, no text, no badges, no logos; navy trousers, black boots, navy cap.\n\n" + LAY.format("listening, pointing the way, reassuring smile")),
]
MPS = "Marina wears her pirate costume (black jacket with gold buttons, white shirt, red headscarf, eye patch pushed up on her forehead), both eyes visible."
LPS = "Laura wears her pirate costume (black waistcoat, striped top, red headscarf, eye patch on her forehead)."
ME = "Marina wears her everyday outfit (rust-red shirt, dark jeans, brown ankle boots)."
LE = "Laura wears her everyday outfit (sage-green blouse, denim jacket, dark jeans)."
S["main_scenes"] = [
("scene-01 · A phone call from Laura", ["marina"], ME, "Scene: Marina's cosy Madrid kitchen on a January evening, pots and herbs, warm lamp light, rain on the window. Marina holds her phone to her ear (blank screen) with a wooden spoon in the other hand, surprised and delighted, as if she has just heard great news."),
("scene-02 · At the fabric shop", ["marina", "laura", "dependienta"], ME + " " + LE, "Scene: an old-fashioned Madrid fabric shop with wooden shelves full of rolls of colourful fabric (no writing). The shop assistant measures black fabric on the counter with her tape measure; Marina holds up a red headscarf and Laura holds an eye patch to her face, both laughing."),
("scene-03 · Sewing the costumes", ["marina", "laura"], ME + " " + LE, "Scene: Marina's small living room late at night, a sewing machine on the table, black fabric and gold buttons everywhere, a lamp. Marina holds up a black pirate jacket with one sleeve clearly much longer than the other, confused; Laura is doubled over with laughter, tears of laughter in her eyes."),
("scene-04 · On the train", ["marina", "laura"], MPS + " " + LPS, "Scene: inside a Spanish long-distance train carriage, bright daylight, Andalusian countryside with olive trees through the window. Marina and Laura sit side by side in their pirate costumes, laughing. Across the aisle, softly out of focus, passengers in fun costumes: a clown, an astronaut and a group of bearded men dressed as flamenco dancers in polka-dot dresses."),
("scene-05 · Welcome to Cádiz", ["marina", "laura", "rocio"], MPS + " " + LPS, "Scene: outside Cádiz train station on a sunny afternoon, blue sky, the sea sparkling nearby, palm trees, white buildings. Rocío in her sailor costume greets Marina and Laura with open arms and a big laugh; Marina smiles shyly, Laura hugs her cousin."),
("scene-06 · The chirigotas", ["marina", "rocio"], MPS, "Scene: a crowded little square in old Cádiz in the late afternoon, white and pastel buildings with balconies, coloured paper streamers. On a small wooden platform, a group of men in identical funny costumes (giant yellow chicks) sing with guitars and a drum; the crowd laughs. In front, Rocío whispers a joke into Marina's ear and Marina bursts out laughing."),
("scene-07 · Fried fish in a paper cone", ["marina", "freidor"], MPS, "Scene: the counter of a traditional Cádiz fried-fish shop open to the street, golden fried fish on trays behind glass (no writing). The owner hands Marina a white paper cone full of fried fish and crispy fritters, winking; Marina smells it with delight."),
("scene-08 · Lost in the crowd", ["marina"], MPS, "Scene: a narrow street in Cádiz at night, packed with people in costumes, many of them pirates, coloured lights and streamers above. Marina stands in the middle of the crowd, turning around, looking lost and worried, holding up her phone with a black, dead screen."),
("scene-09 · Asking for help", ["marina", "policia"], MPS, "Scene: a street corner in Cádiz at night, warm street lamps, people in costumes softly out of focus. The police officer listens kindly to Marina and points down the street with her arm, explaining the way; Marina looks relieved."),
("scene-10 · At the cathedral", ["marina", "laura", "rocio"], MPS + " " + LPS, "Scene: the square in front of Cádiz Cathedral at night, the big golden-yellow dome glowing under the lights, people in costumes around. Laura runs to Marina and hugs her tightly; Rocío smiles with relief, hand on her heart."),
("scene-11 · A song about us", ["marina", "laura", "rocio"], MPS + " " + LPS, "Scene: a festive square in Cádiz late at night, strings of lights, confetti in the air. A group of singers in funny costumes points at Marina and Laura while singing; the whole crowd laughs; Marina, Laura and Rocío laugh and dance together, arms around each other."),
("scene-12 · Sunset at La Caleta", ["marina", "laura"], ME + " A camel coat. " + LE, "Scene: La Caleta beach in Cádiz at sunset, golden sand, small fishing boats, the old stone castle at the end of the beach, the sky orange and pink over the sea. Marina and Laura walk barefoot along the water's edge carrying their shoes, tired and happy, talking and smiling."),
]
S["thumb_outfit"] = MPS
S["thumb_body"] = "YouTube thumbnail art: Marina on the RIGHT, face large and close to the camera, laughing joyfully in her pirate costume, confetti and coloured streamers around her. Behind her, softly out of focus, a festive Cádiz street at dusk full of people in costumes, and the golden dome of the cathedral. Leave the left half calm and empty for a title added later."
S["prompts_head"] = """# EP13 MAIN · Mi primer Carnaval de Cádiz (Marina) · Gemini prompts

Story: Marina and Laura go to the Cádiz Carnival dressed as pirates, meet Laura's cousin Rocío, hear the chirigotas, eat fried fish, get separated in the crowd and meet again at the cathedral. A2–B1. Publishes Sun 7 Feb 2027.
Make the 6 character sheets FIRST, then attach them to the scenes as marked (📎). Upload order: sheets → scene-01 … scene-12 → thumb-art. Full-size originals, 16:9. The spin-off (Mon 8 Feb) uses the same sheets except Rocío.
"""
S["spin_prompts_head"] = """# Spin-off EP13 · Conversaciones en el Carnaval · Gemini prompts

Use the **same character sheets as EP13 Main** (sheet-marina-ep13, sheet-laura-ep13, sheet-dependienta, sheet-freidor, sheet-policia); their prompts are in `content/sunday/ep13/GEMINI_PROMPTS.md`. If you start a new Gemini chat, make them again first.
In every scene Marina is on the LEFT and the other person on the RIGHT, both from the waist up, so the speech bubbles fit. Send the images back labelled 01A … 04B. No thumbnail prompt: conversation videos use thumbnail B (speech bubbles on the EP13 thumb-art). Publishes Mon 8 Feb 2027.
"""
S["spin_scenes"] = [
("01A", "Fabric shop (wide)", "dependienta", ME, "Scene: an old-fashioned Madrid fabric shop, wooden shelves full of rolls of colourful fabric (no writing). Marina on the LEFT, the shop assistant on the RIGHT behind the counter, facing each other, shown from the waist up, faces in the upper half of the frame. The assistant unrolls black fabric on the counter; Marina looks interested."),
("01B", "Fabric shop (closer)", "dependienta", ME, "Scene: closer shot in the fabric shop. Marina on the LEFT, holding up two red headscarves, delighted; the shop assistant on the RIGHT showing her a handful of gold buttons. Both from the waist up, faces in the upper half."),
("02A", "On the train (wide)", "laura", MPS + " " + LPS, "Scene: inside a Spanish long-distance train, Andalusian olive groves through the window. Marina on the LEFT and Laura on the RIGHT sit facing each other across a small table, from the waist up, faces in the upper half; passengers in fun costumes softly out of focus behind. Laura points at something across the aisle, laughing; Marina covers her mouth, laughing too."),
("02B", "On the train (closer)", "laura", MPS + " " + LPS, "Scene: closer shot on the train. Marina on the LEFT, sceptical, eyebrows raised, smiling; Laura on the RIGHT, serious for a moment, raising one finger as if giving an important warning. Both from the waist up, faces in the upper half."),
("03A", "Freiduría (wide)", "freidor", MPS, "Scene: a traditional fried-fish shop in Cádiz open to the street, trays of golden fried fish behind the glass counter (no writing), people in costumes outside. Marina on the LEFT at the counter, the owner on the RIGHT behind it, facing each other, from the waist up, faces in the upper half. He smiles, ready to take her order."),
("03B", "Freiduría (closer)", "freidor", MPS, "Scene: closer shot at the freiduría. Marina on the LEFT holding a white paper cone of fried fish, smelling it with delight; the owner on the RIGHT, laughing, putting a finger to his lips as if keeping a secret. Both from the waist up, faces in the upper half."),
("04A", "Asking for help (wide)", "policia", MPS, "Scene: a street corner in old Cádiz at night, warm street lamps, people in costumes softly out of focus. Marina on the LEFT, worried, holding up her phone with a black dead screen; the police officer on the RIGHT, listening kindly. Both from the waist up, faces in the upper half."),
("04B", "Asking for help (closer)", "policia", MPS, "Scene: closer shot on the Cádiz street at night. Marina on the LEFT, relieved and smiling; the police officer on the RIGHT pointing down the street with her arm, explaining the way, a glimpse of a glowing golden dome far behind. Both from the waist up, faces in the upper half."),
]
build(S)
