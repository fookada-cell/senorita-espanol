# EP14 v2: owner's story formula (content/STORY-FORMULA.md): problem title, English hook,
# the grammar point (the verb QUEDAR and its meanings) causes the plot: Elena only hears
# "sí nos queda una" and books next Sunday. One-face thumbnail, no place names.
import os, re
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "ep14_data.py")).read()
src = re.sub(r"\nbuild\(S\)\s*$", "\n", src)
g = {"__file__": os.path.join(here, "ep14_data.py")}
exec(compile(src, "ep14_data.py", "exec"), g)
S, build = g["S"], g["build"]
S["slug"] = "Senorita-SUNDAY-EP14-que-corte-full-video-subtitled-1080p-v3"
sc = {sid: [list(r) for r in rows] for sid, _, rows in S["scenes"]}
titles = {sid: t for sid, t, _ in S["scenes"]}
sc["01"][4] = ["«Elena, ¿quedamos el domingo que viene para cenar? Es San Valentín».", "\"Elena, shall we meet next Sunday for dinner? It's Valentine's Day.\""]
sc["03"][1] = ["Me pruebo un vestido rojo. Me queda bien, pero no me siento yo misma.", "I try on a red dress. It looks fine on me, but I don't feel like myself."]
titles["04"] = "Is there a table left?"
sc["04"] = [
 ["Rubén me escribe: «¿Eliges tú el restaurante? Tú conoces mejor el centro».", "Rubén texts me: \"Will you choose the restaurant? You know the centre better.\""],
 ["Llamo a un restaurante en La Latina: «Hola, ¿les queda alguna mesa para el domingo?».", "I call a restaurant in La Latina: \"Hello, have you got a table left for Sunday?\""],
 ["«Lo siento, para San Valentín no nos queda ninguna». ¡Y en el segundo restaurante, igual!", "\"Sorry, for Valentine's Day we haven't got any left.\" And at the second restaurant, the same!"],
 ["En un restaurante pequeño cerca de la Plaza Mayor, el camarero habla muy rápido: «Para el domingo que viene, sí nos queda una, a las diez y media».", "At a small restaurant near the Plaza Mayor, the waiter speaks very fast: \"For the Sunday after, yes, we've got one left, at half past ten.\""],
 ["Yo solo oigo «sí nos queda una» y contesto muy contenta: «¡Perfecto! ¡Me la quedo!».", "I only hear \"yes, we've got one left\" and I answer, very happy: \"Perfect! I'll take it!\""],
]
sc["07"][1] = ["«¡Pero llamé el lunes!», le digo. Él mira otra vez: «Ah, sí… su reserva es para el domingo que viene».", "\"But I phoned on Monday!\" I tell him. He looks again: \"Ah, yes… your booking is for next Sunday.\""]
sc["07"][2] = ["«El domingo que viene»… ¡Yo solo oí «sí nos queda una»! ¡Qué corte! Quiero desaparecer.", "\"Next Sunday\"… I only heard \"yes, we've got one left\"! How embarrassing! I want to disappear."]
sc["08"][3] = ["El camarero, un señor mayor, nos pone una vela en la mesa: «¿Os quedáis a cenar? Para vosotros, siempre queda una mesa».", "The waiter, an older man, puts a candle on our table: \"Are you staying for dinner? For you two, there's always a table left.\""]
sc["12"][2] = ["Por cierto, la reserva del domingo que viene… ¡no la he cancelado! Ya tenemos plan para nuestra segunda cita.", "By the way, the booking for next Sunday… I haven't cancelled it! We already have a plan for our second date."]
sc["12"][3] = ["Esta vez, eso sí, ¡voy a llevar paraguas!", "This time, though, I'm going to take an umbrella!"]
sc["12"][4] = ["En español, «quedar» tiene muchos significados. Pero mi favorito es este: quedar con Rubén.", "In Spanish, \"quedar\" has lots of meanings. But my favourite is this one: meeting up with Rubén."]
S["scenes"] = [(sid, titles[sid], [tuple(r) for r in sc[sid]]) for sid, _, _ in S["scenes"]]
S["S"][2] = ("¡Qué corte!", S["S"][2][1], 33)
S["host"]["M001"] = "Have you ever got the day wrong for something really important? Elena has a first date on Valentine's Day… and one little verb causes a big problem. Listen for the verb \"quedar\": it means to meet, to look good on you, to have something left… and more. Three steps: listen with Spanish subtitles, then with the English translation, then at natural speed with no subtitles. Let's start!"
S["host"]["M008"] = "Thanks for listening. Tell me in the comments, in Spanish if you can: what's your idea of a perfect first date? Start with \"Me gustaría quedar…\"."
S["Q"][1] = ("¿Por qué Elena reserva el día equivocado? ¿Qué hacen después?", "Why does Elena book the wrong day? What do they do next?")
S["V"] = [("apetecer", "to feel like (¿Te apetece…? = Would you like…?)"), ("la cita", "the date"), ("quedar (con alguien)", "to meet up (with someone)"), ("quedar bien / genial", "to look good on, to suit"),
 ("quedar (mesas)", "to be left (¿Les queda alguna mesa? = Have you got a table left?)"), ("quedarse algo", "to take, to keep (me la quedo = I'll take it)"), ("quedarse", "to stay (¿Os quedáis? = Are you staying?)"), ("reservar una mesa", "to book a table"),
 ("el domingo que viene", "next Sunday"), ("empapado", "soaking wet"), ("el ramo de flores", "the bunch of flowers"), ("equivocarse de día", "to get the day wrong"),
 ("la vela", "the candle"), ("darse cuenta de", "to realise"), ("guiñar un ojo", "to wink"), ("lo importante", "what matters")]
S["approval_head"] = """# EP14 · ¡Qué corte! (How Embarrassing!) · Elena · for approval (v2)

**v2 (30 Dec 2026), rewritten with the owner's story formula (`content/STORY-FORMULA.md`):** the title is now a problem, not "My First…"; the English opening asks a hook question; the grammar point (**the verb QUEDAR**: to meet, to look good on, to be left, to take, to stay) causes the plot: on the phone Elena only hears *«sí nos queda una»* and books **next** Sunday. Small laughs throughout, a reversal (plan B in an old bar is the best dinner of their lives), and a warm last line about *quedar*. The everyday problem (a first date that goes wrong) comes first; Madrid is the flavour.
**YouTube title (proposal):** I Booked the Wrong Day for Our First Date! 🇪🇸 Learn the Spanish Verb QUEDAR with an Easy Story (A2–B1) · **Thumbnail:** one big face (Elena, soaking wet, blushing, hand on forehead) + **¡QUÉ CORTE!**, ES+UK flags, level badge, no place names.
**Publishes:** Sun 14 Feb 2027, Valentine's Day (story) · Mon 15 Feb 2027 (conversations) · **Level:** A2–B1 · **Voices:** Cristina reads Elena's Spanish, Daniel hosts in English (as in EP11).
**Characters:** Elena (32, EP01–EP03, EP11) · Rubén, her triathlon coach (EP11) · Nuria, her friend from the club (EP11) · a restaurant waiter · an older waiter in a traditional bar
**When:** February 2027, while Elena is still training for the April triathlon of EP11.
**Grammar in this story:** **quedar** in 5 meanings (*¿quedamos?, te queda genial, ¿les queda alguna mesa?, me la quedo, ¿os quedáis?*) · **llevar + gerund** (*lleva semanas mirándote*) · **imperfecto** (*aquí venía con mi abuelo, me daba miedo el agua*) vs **indefinido** (*llamé el lunes, solo oí*) · **pretérito perfecto** (*ha sido la mejor cena*) · *apetecer*, *darse cuenta de* · *lo importante no es… sino…*"""
conv = S["conv"]
r3 = [list(r) for r in conv[2][3]]
r3[8] = ["Maitre", "Lo siento mucho, hoy no nos **queda** ninguna mesa libre. Es San Valentín.", "I'm very sorry, we haven't got a single table left tonight. It's Valentine's Day."]
conv[2] = (conv[2][0], conv[2][1], conv[2][2], [tuple(r) for r in r3], [["¿Tienen reserva?", "Do you have a booking? (formal, plural)"], ["A nombre de…", "In the name of…"], ["¡No puede ser!", "That can't be!"], ["Me he equivocado de día.", "I've got the wrong day."], ["No nos queda ninguna mesa.", "We haven't got a table left."], ["Como usted quiera.", "As you wish. (formal)"]])
S["pack_head"] = S["pack_head"].replace("*Mi primera cita*", "*¡Qué corte!*").replace("(Elena's Valentine's date with Rubén)", "(Elena's Valentine's date: the verb quedar)") + "\n**v2:** conversation 3 now uses *no nos queda ninguna mesa*; the four conversations practise four meanings of **quedar** (*¿a qué hora quedamos?, ¿qué tal te queda?, no nos queda ninguna mesa, ¿os quedáis?*)."
r4 = [list(r) for r in conv[3][3]]
r4[2] = ["Camarero", "Para vosotros, la mejor: la de la ventana. ¿Os quedáis a cenar?", "For you, the best one: the one by the window. Are you staying for dinner?"]
r4[3] = ["Elena", "Sí, nos quedamos. Rubén dice que aquí hacen los mejores bocadillos de calamares de Madrid.", "Yes, we're staying. Rubén says they make the best squid sandwiches in Madrid here."]
conv[3] = (conv[3][0], conv[3][1], conv[3][2], [tuple(r) for r in r4], [["¿Tiene una mesa para dos?", "Have you got a table for two? (formal)"], ["¿Os quedáis a cenar?", "Are you staying for dinner? (to two or more people)"], ["Sí, nos quedamos.", "Yes, we're staying."], ["Marchando.", "Coming right up."], ["¿Estáis celebrando algo?", "Are you celebrating something?"], ["¡Qué detalle!", "How thoughtful!"]])
S["approval_spin"] = "**Spin-off (Mon 15 Feb):** `content/spinoffs/semana-14/PRODUCTION_PACK.md`: 4 conversations, each with a different meaning of *quedar*: Rubén's invitation (*¿a qué hora quedamos?*) · choosing an outfit with Nuria (*¿qué tal te queda?*) · the booking problem (*no nos queda ninguna mesa*, usted) · plan B at the old bar (*¿os quedáis a cenar?*)."
ED = g["ED"]; EDW = g["EDW"]
ms = [list(x) for x in S["main_scenes"]]
ms[3] = ["scene-04 · Is there a table left?", ["elena"], "Elena wears a cosy grey jumper and jeans.", "Scene: Elena's Madrid living room in the evening, warm lamp light. Elena sits on the sofa with her phone to her ear (blank screen), punching the air with her free hand in happy victory, beaming, not noticing the small calendar on the wall behind her (no readable numbers or writing)."]
S["main_scenes"] = [tuple(x) for x in ms]
S["thumb_outfit"] = EDW
S["thumb_body"] = "YouTube thumbnail art: Elena on the RIGHT, her face large and close to the camera, soaking wet hair, blushing bright red, one hand on her forehead, eyes squeezed half shut and teeth clenched in a comic 'how embarrassing!' grimace, holding a bunch of yellow tulips. Behind her, softly out of focus, only rain and warm blurred night lights: no buildings, statues or landmarks. Leave the left half calm and empty for a big title added later."
S["prompts_head"] = S["prompts_head"].replace("# EP14 MAIN · Mi primera cita (Elena) · Gemini prompts", "# EP14 MAIN · ¡Qué corte! (Elena) · Gemini prompts · v2").replace("she books the wrong day", "on the phone she only hears «sí nos queda una» and books the wrong Sunday") + "**Thumbnail:** one big expressive face, no landmarks; I add the title «¡QUÉ CORTE!», the ES+UK flags and the level badge.\n"
S["spin_prompts_head"] = S["spin_prompts_head"].replace("Conversaciones de San Valentín", "¡Qué corte!: Conversaciones (v2)")
build(S)
