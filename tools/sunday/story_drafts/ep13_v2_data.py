# EP13 v2: rewritten with the owner's strategy review (30 Dec 2026):
# problem/twist title, English hook question, grammar point (si + present) causes the plot,
# a small laugh every few lines, an unexpected reversal and a warm last line,
# thumbnail = one expressive face, short Spanish title, no place names.
import os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "ep13_data.py")).read()
src = re.sub(r"\nbuild\(S\)\s*$", "\n", src)
g = {"__file__": os.path.join(here, "ep13_data.py")}
exec(compile(src, "ep13_data.py", "exec"), g)
S, D, build = g["S"], g["D"], g["build"]
STYLE, LAY = g["STYLE"], g["LAY"]
MPS, LPS, ME, LE = g["MPS"], g["LPS"], g["ME"], g["LE"]

S["slug"] = "Senorita-SUNDAY-EP13-perdida-en-el-carnaval-full-video-subtitled-1080p-v3"
S["slang"] = {"S01": "05", "S02": "03", "S03": "11"}
S["scenes"] = [
("01", "A plan with Laura", [
 ("Hola, soy Marina. Tengo veintisiete años, soy cocinera y vivo en Madrid.", "Hi, I'm Marina. I'm twenty-seven, I'm a cook and I live in Madrid."),
 ("Un día de enero, mi amiga Laura me llama muy contenta: «¿Vienes conmigo al Carnaval de Cádiz? Mi prima Rocío vive allí».", "One day in January, my friend Laura calls me, very excited: \"Will you come with me to the Cádiz Carnival? My cousin Rocío lives there.\""),
 ("Nunca he estado en Cádiz, pero todo el mundo dice que su carnaval es el más divertido de España.", "I've never been to Cádiz, but everyone says its carnival is the most fun in Spain."),
 ("«¡Claro que sí!», le contesto. «Pero… ¿de qué nos vamos a disfrazar?».", "\"Of course!\" I answer. \"But… what are we going to dress up as?\""),
 ("Laura lo tiene muy claro: «¡De piratas! Cádiz es una ciudad de mar».", "Laura knows exactly: \"As pirates! Cádiz is a city by the sea.\""),
]),
("02", "At the fabric shop", [
 ("El sábado vamos a una tienda de telas en el centro de Madrid.", "On Saturday we go to a fabric shop in the centre of Madrid."),
 ("La dependienta nos pregunta: «¿Cuántos metros necesitan?». Nosotras no tenemos ni idea.", "The shop assistant asks us: \"How many metres do you need?\" We have no idea."),
 ("Al final compramos cuatro metros de tela negra, dos pañuelos rojos y unos botones dorados.", "In the end we buy four metres of black fabric, two red headscarves and some gold buttons."),
 ("También compramos dos parches para el ojo. Laura se pone uno… y choca con una estantería.", "We also buy two eye patches. Laura puts one on… and walks into a shelf."),
 ("«Un pirata con un solo ojo es un pirata peligroso», dice muy seria.", "\"A pirate with only one eye is a dangerous pirate,\" she says, very seriously."),
]),
("03", "One sleeve too long", [
 ("Por la noche, cosemos los disfraces en mi casa con la máquina de coser de Laura.", "In the evening we sew the costumes at my place with Laura's sewing machine."),
 ("Yo sé cocinar muy bien, pero coser… ¡no tanto!", "I can cook very well, but sew… not so much!"),
 ("Mi chaqueta de pirata tiene una manga mucho más larga que la otra.", "My pirate jacket has one sleeve much longer than the other."),
 ("Laura se ríe tanto que llora: «¡Me parto contigo, Marina!».", "Laura laughs so much that she cries: \"You crack me up, Marina!\""),
 ("No tenemos tiempo para arreglarla, así que me la pongo así. ¡Soy una pirata original!", "We haven't got time to fix it, so I wear it like that. I'm an original pirate!"),
]),
("04", "If we get lost…", [
 ("El viernes cogemos el tren a Cádiz. El viaje dura más de cuatro horas.", "On Friday we take the train to Cádiz. The journey takes more than four hours."),
 ("En el tren hay mucha gente disfrazada: payasos, astronautas… ¡y hasta un grupo de flamencas con barba!", "On the train there are lots of people in costume: clowns, astronauts… and even a group of flamenco dancers with beards!"),
 ("Laura me mira muy seria: «Marina, en el carnaval hay muchísima gente. Si nos perdemos, quedamos delante de la catedral».", "Laura looks at me very seriously: \"Marina, there are loads of people at carnival. If we get lost, we meet in front of the cathedral.\""),
 ("«Vale, vale. Si nos perdemos, quedamos delante de la catedral», repito.", "\"OK, OK. If we get lost, we meet in front of the cathedral,\" I repeat."),
 ("Pero por dentro pienso: «¿Perdernos? ¡Qué exagerada es Laura!».", "But inside I think: \"Get lost? Laura is so dramatic!\""),
]),
("05", "Welcome to Cádiz", [
 ("Cuando llegamos a Cádiz, el cielo está azul y el mar brilla por todas partes.", "When we arrive in Cádiz, the sky is blue and the sea shines everywhere."),
 ("Rocío nos espera en la estación. Es simpatiquísima y habla muy, muy rápido.", "Rocío is waiting for us at the station. She's really lovely and she talks very, very fast."),
 ("Cuando nos ve disfrazadas, nos dice: «¡Qué arte tenéis, chiquillas!».", "When she sees us in costume, she says: \"You've got such style, girls!\""),
 ("Luego mira mi manga larga y añade: «Bueno… tú tienes un arte muy especial».", "Then she looks at my long sleeve and adds: \"Well… you've got a very special style.\""),
 ("Dejamos las maletas en su casa y salimos a la calle.", "We leave our suitcases at her house and go out into the street."),
]),
("06", "The chirigotas", [
 ("Las calles están llenas de gente disfrazada, música y risas.", "The streets are full of people in costume, music and laughter."),
 ("En cada plaza, un grupo canta canciones muy graciosas. Se llaman chirigotas.", "In every square, a group sings very funny songs. They're called chirigotas."),
 ("Cantan sobre la política, el fútbol, los turistas… ¡sobre todo!", "They sing about politics, football, tourists… about everything!"),
 ("Yo no entiendo todas las palabras, porque los gaditanos hablan muy rápido.", "I don't understand every word, because people from Cádiz speak very fast."),
 ("Rocío señala a un hombre vestido de pollito gigante: «Es mi primo Manolo. ¡Su chirigota es la más graciosa de Cádiz!».", "Rocío points at a man dressed as a giant chick: \"That's my cousin Manolo. His chirigota is the funniest in Cádiz!\""),
]),
("07", "Fried fish in a paper cone", [
 ("A las tres tenemos hambre y vamos a una freiduría, una tienda de pescado frito.", "At three we're hungry and we go to a freiduría, a fried-fish shop."),
 ("Rocío pide para las tres: «Un cuarto de chocos, uno de boquerones y tortillitas de camarones».", "Rocío orders for the three of us: \"A quarter of cuttlefish, one of anchovies and shrimp fritters.\""),
 ("El pescado viene en un cucurucho de papel, y comemos de pie en la calle.", "The fish comes in a paper cone, and we eat standing up in the street."),
 ("Como soy cocinera, le pregunto al dueño por la receta de las tortillitas.", "As I'm a cook, I ask the owner for the recipe for the fritters."),
 ("Él solo sonríe: «Lo siento, guapa. ¡Eso es un secreto de familia!».", "He just smiles: \"Sorry, love. That's a family secret!\""),
]),
("08", "Where are they?", [
 ("Por la noche, hay todavía más gente en las calles. ¡Casi no podemos andar!", "At night there are even more people in the streets. We can hardly walk!"),
 ("Me paro un momento para ver una chirigota y, cuando me doy la vuelta, Laura y Rocío ya no están.", "I stop for a moment to watch a chirigota and, when I turn around, Laura and Rocío are gone."),
 ("Las busco por todas partes, pero solo veo piratas… ¡cientos de piratas! Y ninguno es Laura.", "I look for them everywhere, but I only see pirates… hundreds of pirates! And none of them is Laura."),
 ("Saco el móvil para llamarlas, pero la pantalla está negra. No tengo batería.", "I take out my phone to call them, but the screen is black. My battery is dead."),
 ("Entonces recuerdo el plan: «Si nos perdemos, quedamos delante de la catedral». ¡Muy bien, Marina!", "Then I remember the plan: \"If we get lost, we meet in front of the cathedral.\" Well done, Marina!"),
]),
("09", "Which cathedral?", [
 ("Veo a una policía local y le pregunto: «Perdone, ¿por dónde se va a la catedral?».", "I see a local police officer and ask her: \"Excuse me, which way is the cathedral?\""),
 ("Ella sonríe: «¿A cuál? En Cádiz hay dos: la Catedral Nueva y la Catedral Vieja».", "She smiles: \"Which one? In Cádiz there are two: the New Cathedral and the Old Cathedral.\""),
 ("¿Dos catedrales? ¡Laura no me dijo nada de eso!", "Two cathedrals? Laura didn't tell me anything about that!"),
 ("«Pues… a la más famosa», le digo. «Entonces, la Nueva, la de la cúpula dorada», contesta ella.", "\"Well… the most famous one,\" I tell her. \"Then the New one, the one with the golden dome,\" she answers."),
 ("«Siga recto por esta calle y gire a la izquierda en la plaza. Está a cinco minutos».", "\"Go straight along this street and turn left at the square. It's five minutes away.\""),
]),
("10", "Alone at the cathedral", [
 ("La Catedral Nueva es enorme, y su cúpula dorada brilla con las luces de la noche.", "The New Cathedral is huge, and its golden dome shines in the night lights."),
 ("Me pongo delante de la puerta y espero. Diez minutos. Veinte minutos. Nadie.", "I stand in front of the door and wait. Ten minutes. Twenty minutes. Nobody."),
 ("Un hombre disfrazado de loro se acerca: «¿Estás bien, pirata?». «Sí… es que he perdido a mi tripulación».", "A man dressed as a parrot comes over: \"Are you OK, pirate?\" \"Yes… I've just lost my crew.\""),
 ("Empiezo a pensar que voy a pasar la noche sola, con una manga más larga que la otra.", "I start to think I'm going to spend the night alone, with one sleeve longer than the other."),
 ("Pero de repente, oigo una canción que viene de una calle cercana…", "But suddenly, I hear a song coming from a nearby street…"),
]),
("11", "A song for Marina", [
 ("Una chirigota canta: «Se busca una pirata de Madrid, sin batería y con una manga más larga que la otra».", "A chirigota is singing: \"Wanted: a pirate from Madrid, with a dead battery and one sleeve longer than the other.\""),
 ("¡Esa pirata soy yo! Sigo la música hasta una plaza pequeña, delante de una iglesia antigua: la Catedral Vieja.", "That pirate is me! I follow the music to a small square, in front of an old church: the Old Cathedral."),
 ("Allí están los pollitos gigantes… y delante, Laura y Rocío, gritando mi nombre.", "There are the giant chicks… and in front of them, Laura and Rocío, shouting my name."),
 ("«¡Qué pasada!», les digo. «¿Una canción solo para encontrarme?».", "\"This is amazing!\" I tell them. \"A song just to find me?\""),
 ("Rocío se ríe: «Es la chirigota de mi primo. Aquí, si te pierdes, no te busca la policía: ¡te busca una chirigota!».", "Rocío laughs: \"It's my cousin's chirigota. Here, if you get lost, the police don't look for you: a chirigota does!\""),
]),
("12", "Which one?", [
 ("Laura me abraza: «¡Te dije “la catedral”!». «¡Sí, pero no me dijiste cuál!», le contesto.", "Laura hugs me: \"I told you 'the cathedral'!\" \"Yes, but you didn't tell me which one!\" I answer."),
 ("Rocío se pone roja: para ella, «la catedral» siempre es la vieja, la de su barrio.", "Rocío goes red: for her, \"the cathedral\" is always the old one, the one in her neighbourhood."),
 ("Esa noche bailamos con los pollitos gigantes hasta las tres de la mañana.", "That night we dance with the giant chicks until three in the morning."),
 ("El domingo, antes de volver a Madrid, vemos la puesta de sol en la playa de La Caleta.", "On Sunday, before going back to Madrid, we watch the sunset on La Caleta beach."),
 ("Y pienso: en Cádiz, si te pierdes, no necesitas el móvil. Alguien canta para encontrarte.", "And I think: in Cádiz, if you get lost, you don't need your phone. Someone sings to find you."),
]),
]
S["host"] = {
 "M001": "What would you do if you got lost at a huge street party, in a city you don't know, with a dead phone? That's Marina's problem this week, at the Carnival of Cádiz. Listen for one very useful sentence: \"Si nos perdemos, quedamos…\", \"If we get lost, we'll meet…\". Three steps: listen with Spanish subtitles, then with the English translation, then at natural speed with no subtitles. Let's start!",
 "M008": "Thanks for listening. Tell me in the comments, in Spanish if you can: what do you do if you get lost in a new city? Start with \"Si me pierdo…\".",
 "M009": "Subscribe, so you do not miss Marina's next story."}
S["Q"] = [("¿Qué plan tienen Laura y Marina si se pierden?", "What plan do Laura and Marina have if they get lost?"),
 ("¿Por qué Marina no encuentra a sus amigas en la catedral? ¿Cómo las encuentra al final?", "Why doesn't Marina find her friends at the cathedral? How does she find them in the end?"),
 ("¿Y tú? ¿Qué haces si te pierdes en una ciudad nueva?", "And you? What do you do if you get lost in a new city?")]
S["S"] = [("¡Qué arte!", "\"Qué arte\" is very Andalusian. \"Tener arte\" means having charm, style and grace. You say it to someone who dances, dresses or talks with style.", 23),
 ("¡Me parto!", "\"Me parto\", or \"me parto de risa\", means \"I'm cracking up\": I'm laughing so much. \"Me parto contigo\" means \"you crack me up\".", 14),
 ("¡Qué pasada!", "\"Qué pasada\" means \"How amazing!\" or \"This is incredible!\". You hear it all the time in Spain, especially from young people.", 54)]
S["V"] = [("disfrazarse de", "to dress up as"), ("el disfraz", "the costume"), ("la tela", "the fabric"), ("coser", "to sew"),
 ("la manga", "the sleeve"), ("arreglar", "to fix, to mend"), ("quedar", "to arrange to meet"), ("perderse", "to get lost"),
 ("darse la vuelta", "to turn around"), ("la batería", "the (phone) battery"), ("¿por dónde se va a…?", "which way is…?"), ("¿cuál?", "which one?"),
 ("seguir recto", "to go straight on"), ("de repente", "suddenly"), ("se busca", "wanted, looking for"), ("la puesta de sol", "the sunset")]
S["approval_head"] = """# EP13 · ¡Perdida en el Carnaval! (Lost at Carnival) · Marina · for approval (v2)

**v2 (30 Dec 2026), rewritten with the owner's strategy review:** the title is now a problem, not "My First…"; the English opening asks a hook question; the grammar point (**si + present**: *si nos perdemos, quedamos…*) causes the plot; there's a small laugh every few lines; the twist is that **Cádiz has two cathedrals**, and the warm last line pays it off. The everyday problem (lost, phone dead) comes first; Cádiz is the flavour.
**YouTube title (proposal):** Lost at Carnival with a Dead Phone 🇪🇸 Learn Spanish "Si" + Present with an Easy Story (A2–B1) · **Thumbnail:** one big face (Marina, lost, dead phone) + **¡PERDIDA!**, ES+UK flags, level badge, no place names.
**Publishes:** Sun 7 Feb 2027 (story) · Mon 8 Feb 2027 (conversations), carnival weekend · **Level:** A2–B1 · **Voices:** Cristina reads Marina's Spanish, Daniel hosts in English (as in EP10).
**Characters:** Marina (27, EP04–EP06, EP10) · Laura (her friend) · Rocío, Laura's cousin in Cádiz · Manolo, Rocío's cousin, who leads a chirigota dressed as giant chicks · a fabric-shop assistant · the owner of a freiduría · a local police officer
**Grammar in this story:** **si + present** for plans and advice (*si nos perdemos, quedamos… / si te pierdes, no necesitas…*) · present tense story · **pretérito perfecto** (*nunca he estado, he perdido*) · one past (*no me dijo, te dije*) · **¿cuál?** vs **¿qué?** · *se* impersonal (*¿por dónde se va?, se busca*) · formal imperative (*siga recto, gire*)"""
S["approval_spin"] = "**Spin-off (Mon 8 Feb):** `content/spinoffs/semana-13/PRODUCTION_PACK.md`: 4 conversations: buying fabric (usted) · the plan on the train with Laura · ordering at the freiduría · asking a police officer for help (usted, now with the «¿A cuál?» twist)."
conv = S["conv"]
conv[3] = ("Pidiendo ayuda", "Asking a police officer for help", "Policia", [
 ("Marina", "Perdone, ¿me puede ayudar?", "Excuse me, can you help me?"),
 ("Policia", "Claro. ¿Qué ocurre?", "Of course. What's wrong?"),
 ("Marina", "He **perdido** a mis amigas y mi móvil no tiene **batería**.", "I've lost my friends and my phone has no battery."),
 ("Policia", "Tranquila, esta noche pasa mucho. ¿Cómo son sus amigas?", "Don't worry, it happens a lot tonight. What do your friends look like?"),
 ("Marina", "Van disfrazadas de piratas, como yo.", "They're dressed as pirates, like me."),
 ("Policia", "¡Uf! Esta noche hay cientos de piratas en Cádiz.", "Phew! There are hundreds of pirates in Cádiz tonight."),
 ("Marina", "Pero tenemos un **punto de encuentro**: la catedral. ¿Por dónde se va?", "But we have a meeting point: the cathedral. Which way is it?"),
 ("Policia", "¿A cuál? En Cádiz hay dos catedrales.", "Which one? There are two cathedrals in Cádiz."),
 ("Marina", "¿Dos? ¡Mi amiga no me dijo nada! Pues… a la más famosa.", "Two? My friend didn't tell me anything! Well… the most famous one."),
 ("Policia", "La Nueva, la de la cúpula dorada. Siga recto y gire a la izquierda en la plaza.", "The New one, with the golden dome. Go straight on and turn left at the square."),
 ("Marina", "Recto y a la izquierda. ¿Está lejos?", "Straight on and to the left. Is it far?"),
 ("Policia", "No, a cinco minutos andando. Si no encuentra a sus amigas, vuelva aquí.", "No, five minutes' walk. If you don't find your friends, come back here."),
 ("Marina", "¡Muchísimas gracias! Es usted muy amable.", "Thank you so much! You're very kind."),
], [["¿Me puede ayudar?", "Can you help me? (formal)"], ["He perdido a mis amigas.", "I've lost my friends."], ["¿Por dónde se va?", "Which way is it?"], ["¿A cuál?", "Which one?"], ["Siga recto y gire a la izquierda.", "Go straight on and turn left. (formal)"], ["Es usted muy amable.", "You're very kind. (formal)"]])

D["manolo"] = "Manolo exactly as in his attached character sheet (about 45, round friendly face, big black moustache, in a giant fluffy yellow chick costume with an orange beak-shaped cap, his face fully visible)"
S["sheets"] = S["sheets"] + [
("sheet-manolo", "(new character, no attachment)", "Create a character reference sheet. " + STYLE +
 "\n\nCharacter: Manolo, Rocío's cousin from Cádiz, about 45, the leader of a funny carnival singing group, round friendly face, big black moustache, light-olive skin, twinkling brown eyes of natural size. Costume: a giant fluffy yellow chick costume that covers his body, with an orange beak-shaped cap on his head and orange feet over his shoes; his face is fully visible. He holds a Spanish guitar.\n\n" + LAY.format("singing with his mouth wide open, winking, laughing")),
]
CHICKS = "a carnival singing group of about ten men all dressed in identical giant fluffy yellow chick costumes with orange beak-shaped caps, singing with guitars and a drum"
MLOST = MPS + " Her jacket's right sleeve is clearly much longer than the left."
S["main_scenes"] = [
("scene-01 · A plan with Laura", ["marina"], ME, "Scene: Marina's cosy Madrid kitchen on a January evening, pots and herbs, warm lamp light, rain on the window. Marina holds her phone to her ear (blank screen) with a wooden spoon in the other hand, surprised and delighted, as if she has just heard great news."),
("scene-02 · At the fabric shop", ["marina", "laura", "dependienta"], ME + " " + LE, "Scene: an old-fashioned Madrid fabric shop with wooden shelves full of rolls of colourful fabric (no writing). Laura, wearing a black eye patch over one eye, has just bumped into a shelf and a roll of fabric is falling; Marina laughs with a hand over her mouth; the shop assistant behind the counter watches over her glasses, amused, holding black fabric and a tape measure."),
("scene-03 · One sleeve too long", ["marina", "laura"], ME + " " + LE, "Scene: Marina's small living room late at night, a sewing machine on the table, black fabric and gold buttons everywhere, a lamp. Marina holds up a black pirate jacket with one sleeve clearly much longer than the other, confused; Laura is doubled over with laughter, tears of laughter in her eyes."),
("scene-04 · If we get lost…", ["marina", "laura"], MPS + " " + LPS, "Scene: inside a Spanish long-distance train carriage, bright daylight, Andalusian countryside with olive trees through the window. Laura, very serious, raises one finger as if giving an important rule; Marina rolls her eyes with a smile. Across the aisle, softly out of focus, passengers in fun costumes: a clown, an astronaut and a group of bearded men dressed as flamenco dancers in polka-dot dresses."),
("scene-05 · Welcome to Cádiz", ["marina", "laura", "rocio"], MLOST + " " + LPS, "Scene: outside a seaside train station in southern Spain on a sunny afternoon, blue sky, the sea sparkling nearby, palm trees, white buildings. Rocío in her sailor costume laughs and points at Marina's very long jacket sleeve; Marina shrugs with a funny proud face; Laura giggles."),
("scene-06 · The chirigotas", ["marina", "rocio", "manolo"], MPS, "Scene: a crowded little square in old Cádiz in the late afternoon, white and pastel buildings with balconies, coloured paper streamers. On a small wooden platform, " + CHICKS + "; Manolo, at the front, sings with his mouth wide open. In front of the platform, Rocío points proudly at Manolo and Marina laughs."),
("scene-07 · Fried fish in a paper cone", ["marina", "freidor"], MPS, "Scene: the counter of a traditional Cádiz fried-fish shop open to the street, golden fried fish on trays behind glass (no writing). The owner hands Marina a white paper cone full of fried fish and crispy fritters, putting a finger to his lips as if keeping a secret; Marina smells the fish with delight."),
("scene-08 · Where are they?", ["marina"], MLOST, "Scene: a narrow street in Cádiz at night, packed with people in costumes, many of them pirates in red headscarves, coloured lights and streamers above. Marina stands in the middle of the crowd, turning around, lost and worried, holding up her phone with a black, dead screen."),
("scene-09 · Which cathedral?", ["marina", "policia"], MLOST, "Scene: a street corner in Cádiz at night, warm street lamps, people in costumes softly out of focus. The police officer smiles and holds up two fingers (\"two cathedrals\"); Marina stares at the two fingers, shocked, mouth open."),
("scene-10 · Alone at the cathedral", ["marina"], MLOST, "Scene: the square in front of Cádiz's New Cathedral at night, the huge golden-yellow dome glowing under the lights, the square almost empty. Marina sits alone on the cathedral steps, chin in her hand, sad; beside her a friendly man in a green parrot costume leans down to ask if she is OK. Far away down a side street, a warm glow of light and music notes in the air (no text)."),
("scene-11 · A song for Marina", ["marina", "laura", "rocio", "manolo"], MLOST + " " + LPS, "Scene: a small old square at night in front of a simple old stone church with a modest bell tower, strings of lights. " + CHICKS + ", led by Manolo; Laura and Rocío jump and wave with joy as Marina runs towards them, laughing, her long sleeve flapping."),
("scene-12 · Which one?", ["marina", "laura", "rocio"], ME + " A camel coat. " + LE, "Scene: La Caleta beach in Cádiz at sunset, golden sand, small fishing boats, an old stone castle at the end of the beach, the sky orange and pink over the sea. Marina, Laura and Rocío sit together on the sand, arm in arm, laughing, Rocío holding up one finger as if saying \"the old one!\"."),
]
S["thumb_outfit"] = MLOST
S["thumb_body"] = "YouTube thumbnail art: Marina on the RIGHT, her face large and close to the camera, eyes wide and eyebrows raised in comic panic, mouth open, holding up her phone with a black dead screen. Behind her, softly out of focus, a crowd of people in pirate costumes and coloured carnival lights at night. No buildings or landmarks in focus. Leave the left half calm and empty for a big title added later."
S["prompts_head"] = """# EP13 MAIN · ¡Perdida en el Carnaval! (Marina) · Gemini prompts · v2

Story: Marina and Laura go to the Cádiz Carnival dressed as pirates. On the train Laura's rule is "si nos perdemos, quedamos delante de la catedral". Marina gets lost with a dead phone and waits at the cathedral… but Cádiz has two. Rocío's cousin Manolo and his chirigota (dressed as giant chicks) sing a song about "a pirate from Madrid with one sleeve longer than the other", and that's how she's found. A2–B1. Publishes Sun 7 Feb 2027.
Make the 7 character sheets FIRST, then attach them to the scenes as marked (📎). Upload order: sheets → scene-01 … scene-12 → thumb-art. Full-size originals, 16:9. The spin-off (Mon 8 Feb) uses the same sheets except Rocío and Manolo.
**Keep Marina's long right sleeve in every scene from 05 onwards:** it's the clue that finds her.
**Thumbnail:** one big expressive face, no landmarks; I add the title «¡PERDIDA!», the ES+UK flags and the level badge.
"""
S["spin_scenes"][7] = ("04B", "Asking for help (closer)", "policia", MPS, "Scene: closer shot on the Cádiz street at night. Marina on the LEFT, shocked, mouth open, staring at the officer's hand; the police officer on the RIGHT, smiling, holding up two fingers (\"two cathedrals\"). Both from the waist up, faces in the upper half.")
build(S)
