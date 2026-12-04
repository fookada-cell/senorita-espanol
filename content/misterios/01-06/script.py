# 01/06 · ¿Dónde está el roscón? (Día de Reyes) · Misterios de cada día · A1–A2 · owner's script, 135 lines, ESCENA 1–18
L, M, A = "Lucía", "Marcos", "Abuela Carmen"
R = {"pill": "Repite conmigo"}; RS = {"pill": "Repite conmigo", "slow": 0.85}
def rep(es, en, slow):
    return [(M, es, en, R), (M, slow, en, RS), ("pause", 5)]
S = [
("sec","El misterio"), ("img","IMG_01"),  # ESCENA 1
(L,"¿Dónde está el roscón? ¡Estaba aquí!","Where is the roscón? It was here!"),
(M,"Lo dejé en la mesa, lo juro.","I left it on the table, I swear."),
(A,"Y mi regalo también. ¡Ha desaparecido!","And my present too. It's disappeared!"),
("img","IMG_02"),  # ESCENA 2
(M,"Aprendemos a decir: «¿Dónde está el roscón?» y «No he sido yo».","We learn to say: \"Where is the roscón?\" and \"It wasn't me.\""),
(A,"Tengo que confesaros algo…","I have to confess something to you…"),
(L,"¿Qué pasa? Hoy lo descubrimos.","What's going on? Today we find out."),
(M,"¿Listos? ¡Vamos!","Ready? Let's go!"),
("card","title"),
("sec","Bienvenida"), ("img","IMG_03"),  # ESCENA 3
(L,"¡Hola! Bienvenidos a Misterios de cada día.","Hello! Welcome to Everyday Mysteries."),
(M,"Hablo despacio y claro.","I speak slowly and clearly."),
(A,"Pero hay un detalle importante. Escuchad bien.","But there's an important detail. Listen carefully."),
("sec","Parte 1 – El misterio"), ("img","IMG_04"),  # ESCENA 4
(L,"Anoche vimos la cabalgata en la calle Mayor.","Last night we watched the parade on Calle Mayor."),
(M,"¡Qué bonita! Hacía muchísimo frío.","How lovely! It was really cold."),
(M,"Los Reyes Magos traen regalos, ¿verdad?","The Three Kings bring presents, right?"),
(A,"Sí, y los niños dejan los zapatos en el balcón.","Yes, and children leave their shoes on the balcony."),
(L,"Y hoy, el seis, es el gran día.","And today, the sixth, is the big day."),
(A,"Pues hoy toca el intercambio de regalos.","Well, today it's time to exchange presents."),
(L,"Para Churro, una pelota nueva. Para ti, un pañuelo rojo.","For Churro, a new ball. For you, a red scarf."),
(M,"Y el roscón en medio de la mesa. ¡Perfecto!","And the roscón in the middle of the table. Perfect!"),
(A,"Churro también espera su regalo. Mirad su cara.","Churro is waiting for his present too. Look at his face."),
("img","IMG_05"),  # ESCENA 5
(L,"Vale. ¿Dónde está el roscón? ¿Qué ha pasado?","OK. Where is the roscón? What's happened?"),
(M,"Tranquila. Churro no sabe abrir cajas.","Calm down. Churro can't open boxes."),
(A,"Eso lo dices tú. Churro es muy listo.","That's what you say. Churro is very clever."),
(L,"Y tu pañuelo rojo también ha desaparecido.","And your red scarf has disappeared too."),
(M,"Pues el pañuelo y el roscón… ¡Qué misterio!","So the scarf and the roscón… What a mystery!"),
(L,"Espera. La pelota de Churro sigue en su caja.","Wait. Churro's ball is still in its box."),
(M,"Pues qué raro. ¿Y el pañuelo?","Well, that's strange. And the scarf?"),
(A,"Eso es lo importante. Vamos a buscar en el piso.","That's what matters. Let's search the flat."),
("img","IMG_06"),  # ESCENA 6
(L,"Mirad, hay migas hasta la puerta del patio.","Look, there are crumbs all the way to the courtyard door."),
(M,"Ha sido Churro. Es obvio.","It was Churro. It's obvious."),
(L,"Churro no puede abrir la caja del pañuelo.","Churro can't open the scarf box."),
(A,"Y la corona de papel está en el suelo.","And the paper crown is on the floor."),
(M,"Ya lo veo. Es una pista muy clara.","I can see it. It's a very clear clue."),
(L,"Pues vamos a investigar en el patio.","Then let's investigate in the courtyard."),
(M,"Qué silencio hay en el patio esta mañana.","How quiet the courtyard is this morning."),
(M,"Demasiado silencio. Me preocupa.","Too quiet. It worries me."),
("img","IMG_07"),  # ESCENA 7
(A,"Vosotros sois muy lentos, ¿eh?","You two are very slow, eh?"),
(M,"Oye, yo soy un buen detective.","Hey, I'm a good detective."),
(L,"Vale. Vamos a mirar la corona con calma.","OK. Let's look at the crown calmly."),
(M,"Primero, el roscón. Luego, los regalos.","First, the roscón. Then, the presents."),
(L,"Mira, la corona tiene un agujero pequeño.","Look, the crown has a small hole."),
(A,"Un perro puede morder una corona, ¿verdad?","A dog can bite a crown, right?"),
(M,"Lo ves, lo dice la abuela. Es Churro.","You see, Grandma says so. It's Churro."),
(L,"No tan rápido, Marcos. Hay que pensar.","Not so fast, Marcos. We have to think."),
(A,"Pensad despacio. Hay una pista más.","Think slowly. There's one more clue."),
("sec","¿Qué crees tú?"), ("img","IMG_08"),  # ESCENA 8
(L,"Opción A: Churro se comió el roscón.","Option A: Churro ate the roscón."),
(L,"Opción B: Marcos se comió el roscón por la noche.","Option B: Marcos ate the roscón during the night."),
(L,"¿Qué crees tú? Escribidlo en los comentarios.","What do you think? Write it in the comments."),
("card","options"), ("pause",5),
(A,"¿Y vosotros? ¿Qué pensáis?","And you? What do you think?"),
("pause",5),
("sec","Parte 2 – Primer giro"), ("img","IMG_09"),  # ESCENA 9
(M,"¡Yo no! Anoche me acosté a las diez.","Not me! Last night I went to bed at ten."),
(L,"Pero tienes migas en la camisa.","But you've got crumbs on your shirt."),
(M,"Son de mi tostada. Desayuné aquí, en la cocina.","They're from my toast. I had breakfast here, in the kitchen."),
(A,"Marcos, tú siempre tienes algo en la barba.","Marcos, you always have something in your beard."),
(M,"No he sido yo. Lo juro por mi café.","It wasn't me. I swear on my coffee."),
(L,"Pues yo tengo una duda, Marcos.","Well, I have a question, Marcos."),
(L,"¿Dónde estabas tú a las ocho de la mañana?","Where were you at eight in the morning?"),
(M,"En el balcón, con mi café. Hacía sol.","On the balcony, with my coffee. It was sunny."),
(A,"¿Y ese café? ¿Te lo tomas todos los días?","And that coffee? Do you have it every day?"),
(M,"Abuela, yo tomo café todos los días. Es normal.","Grandma, I have coffee every day. It's normal."),
("img","IMG_10"),  # ESCENA 10
(L,"Vale. Hay otra pista. Mirad la caja del pañuelo.","OK. There's another clue. Look at the scarf box."),
(A,"Tiene una mancha de café en el papel.","It has a coffee stain on the paper."),
(M,"Eso no prueba nada. Estaba en el balcón.","That doesn't prove anything. I was on the balcony."),
(L,"¿Y luego? ¿Qué hiciste?","And then? What did you do?"),
(M,"Luego fui al patio, con mi café.","Then I went to the courtyard, with my coffee."),
(L,"¿Solo? ¿Con tu café? No. Otra vez.","Alone? With your coffee? No. Again."),
(M,"Estaba en el balcón. Luego fui al patio.","I was on the balcony. Then I went to the courtyard."),
(A,"Demasiado raro. Otra vez, Marcos.","Too strange. Again, Marcos."),
(M,"Estaba en el balcón. Luego fui al patio.","I was on the balcony. Then I went to the courtyard."),
("img","IMG_11"),  # ESCENA 11
(L,"Un momento. Churro está en la ventana.","Wait a moment. Churro is at the window."),
(M,"Churro no tiene manos. No puede abrir cajas.","Churro hasn't got hands. He can't open boxes."),
(A,"Eso es verdad. Pero Churro sí puede ayudar.","That's true. But Churro can help."),
(L,"¿Ayudar? ¿A quién? Hoy lo descubrimos.","Help? Help whom? Today we find out."),
(M,"Churro, ¿tú has sido? Dime la verdad.","Churro, was it you? Tell me the truth."),
(L,"Ha dicho que no. Eso ya es una pista.","He said no. That's already a clue."),
(A,"Yo dormía, hija. Pero oí un crujido en la cocina.","I was asleep, dear. But I heard a rustle in the kitchen."),
(L,"¿Un crujido? ¿Como de qué?","A rustle? Of what?"),
(A,"Como de papel de regalo. Muy fuerte.","Like wrapping paper. Very loud."),
(M,"¡Churro ha roto el papel! Ya lo sabía.","Churro has torn the paper! I knew it."),
(L,"Churro no rompe papel. Es muy educado.","Churro doesn't tear paper. He's very well-behaved."),
(A,"Pues él sabe mucho. Ya veréis.","Well, he knows a lot. You'll see."),
("sec","Parte 3 – Segundo giro y solución"), ("img","IMG_12"),  # ESCENA 12
(A,"Bueno. Tengo que confesaros algo.","Well. I have to confess something to you."),
(L,"¿Tú te comiste el roscón?","Did you eat the roscón?"),
(A,"No. Madrugué para preparar una sorpresa.","No. I got up early to prepare a surprise."),
(L,"¿Qué significa «madrugar»?","What does \"madrugar\" mean?"),
(M,"Significa levantarse muy temprano.","It means getting up very early."),
("img","IMG_13"),  # ESCENA 13
(A,"Churro me ayudó. Llevó la corona al patio.","Churro helped me. He took the crown to the courtyard."),
(L,"¿Y cómo lo hizo? Churro no sabe andar con una corona.","And how did he do it? Churro can't walk with a crown."),
(A,"Até la corona a su collar, y él tiró de ella.","I tied the crown to his collar, and he pulled it."),
(M,"¡Churro, qué listo eres!","Churro, how clever you are!"),
(A,"Preparé un desayuno en el patio para todos los vecinos.","I made a breakfast in the courtyard for all the neighbours."),
(M,"¿Y nuestros regalos?","And our presents?"),
(A,"Están en la mesa del patio. Churro ya tiene su pelota.","They're on the courtyard table. Churro already has his ball."),
(L,"¡Hala! ¿Y el regalo de Churro para ti?","Wow! And Churro's present for you?"),
("img","IMG_14"),  # ESCENA 14
(A,"Su regalo es la corona de papel. Me la ha traído él.","His present is the paper crown. He brought it to me."),
(M,"¡Qué fuerte! Churro es el mejor.","No way! Churro is the best."),
(L,"Vale. Significa levantarse muy temprano. Ya lo entiendo.","OK. It means getting up very early. Now I understand."),
(A,"Sí, Churro me ayudó. Y el pañuelo ya lo llevo puesto.","Yes, Churro helped me. And I'm already wearing the scarf."),
(L,"Mirad, el roscón tiene una figurita. ¿Quién la encuentra?","Look, the roscón has a little figure. Who finds it?"),
(A,"Quien encuentra la figurita es el rey o la reina del día.","Whoever finds the figure is the king or queen of the day."),
(M,"Churro es el mejor. Lo digo otra vez.","Churro is the best. I'll say it again."),
(A,"Y mi regalo para vosotros es el roscón entero.","And my present for you is the whole roscón."),
(L,"¿Entero? ¡Pues empezamos ya!","The whole thing? Then let's start now!"),
(M,"Churro, este regalo es para ti. Una pelota nueva.","Churro, this present is for you. A new ball."),
(L,"Venid al patio, que hay roscón para todos.","Come to the courtyard, there's roscón for everyone."),
("sec","Repite conmigo"), ("img","IMG_15"),  # ESCENA 15
(M,"Ahora, repetid conmigo.","Now, repeat after me."),
] + rep("¿Dónde está el roscón?","Where is the roscón?","¿Dónde… está… el… roscón?") \
  + rep("No he sido yo.","It wasn't me.","No… he… sido… yo.") \
  + rep("Tengo que confesaros algo.","I have to confess something to you.","Tengo… que… confesaros… algo.") \
  + rep("Hoy lo descubrimos.","Today we find out.","Hoy… lo… descubrimos.") \
  + rep("Significa levantarse muy temprano.","It means getting up very early.","Significa… levantarse… muy… temprano.") \
  + rep("Churro me ayudó.","Churro helped me.","Churro… me… ayudó.") \
  + rep("Churro es el mejor.","Churro is the best.","Churro… es… el… mejor.") \
  + rep("Madrugué para preparar una sorpresa.","I got up early to prepare a surprise.","Madrugué… para… preparar… una… sorpresa.") + [
("sec","Mini quiz"), ("img","IMG_16"),  # ESCENA 16
(L,"Pregunta uno. ¿Quién llevó el roscón al patio?","Question one. Who took the roscón to the courtyard?"), ("pause",5),
(A,"Yo, con ayuda de Churro.","I did, with Churro's help."),
(L,"Pregunta dos. ¿Dónde estaba el roscón al principio?","Question two. Where was the roscón at the beginning?"), ("pause",5),
(M,"En la mesa, en medio del salón.","On the table, in the middle of the living room."),
(M,"Pregunta tres. ¿Qué pasa en la cabalgata?","Question three. What happens at the parade?"), ("pause",5),
(L,"Pasan los Reyes Magos, con caramelos y regalos.","The Three Kings go by, with sweets and presents."),
("sec","Moraleja"), ("img","IMG_17"),  # ESCENA 17
(A,"A veces, el misterio es solo amor.","Sometimes, the mystery is just love."),
(A,"Madrugué para preparar una sorpresa, y lo vuelvo a hacer.","I got up early to prepare a surprise, and I'd do it again."),
(L,"Tiene razón. La abuela siempre tiene razón.","She's right. Grandma is always right."),
("sec","Cierre y próximo misterio"), ("img","IMG_18"),  # ESCENA 18
(L,"Recordad: ¿Churro o Marcos? Escribidlo en los comentarios.","Remember: Churro or Marcos? Write it in the comments."),
(M,"Leemos todos vuestros comentarios.","We read all your comments."),
(M,"Y si os gusta la historia, suscribíos.","And if you like the story, subscribe."),
(A,"El viernes que viene… alguien llama a la puerta a medianoche.","Next Friday… someone knocks on the door at midnight."),
(L,"¿Quién será? No lo sabemos todavía.","Who could it be? We don't know yet."),
(M,"¡Nos vemos el viernes! Un abrazo.","See you on Friday! A big hug."),
]
