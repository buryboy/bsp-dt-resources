/* Winter Quiz questions. In each question the FIRST option is the correct one —
   the page shuffles the order (the same order in every room). */
/* Quiz settings: Friday 11 December, 9:00–9:45 (Paris time).
   9:00 how to play (2 min) · 9:02–9:37 seven rounds (4 min + 1 min results) · 9:37 reveal · pack up by 9:45 */
const QUIZ = {id:'winter-2026', title:'BSP Winter Quiz', startAt:'2026-12-11T09:00:00+01:00', hostStart:false, intro:120, play:240, gap:60, bonus:3, podium:true,
  groups:[['7H','7T','7X'],['8H','8T','8X'],['9H','9T','9X'],['10H','10T','10X'],['11H','11T','11X'],['13H','13T','13X']]};

const ROUNDS = [
 {name:'Film quotes', blurb:'Which film is the line from?', qs:[
  ['"Mr Frodo, I can\'t carry it for you… but I can carry you."',['The Lord of the Rings: The Return of the King','The Lord of the Rings: The Two Towers','The Lord of the Rings: The Fellowship of the Ring','The Hobbit: An Unexpected Journey']],
  ['"What are you doing in my swamp?!"',['Shrek','Shrek 2','Shrek the Third','Puss in Boots']],
  ['"That\'s got to be the best pirate I\'ve ever seen."',['Pirates of the Caribbean: The Curse of the Black Pearl','Pirates of the Caribbean: Dead Man\'s Chest','Pirates of the Caribbean: At World\'s End','Pirates of the Caribbean: On Stranger Tides']],
  ['"I have a very particular set of skills…"',['Taken','The Equalizer','John Wick','Non-Stop']],
  ['"I\'m watching you, Wazowski. Always watching."',['Monsters, Inc.','Monsters University','Toy Story 2','Inside Out']],
  ['"Come with me if you want to live."',['The Terminator','RoboCop','Predator','Total Recall']],
  ['"It\'s over, Anakin! I have the high ground!"',['Star Wars: Revenge of the Sith','Star Wars: Attack of the Clones','Star Wars: The Phantom Menace','Star Wars: Return of the Jedi']],
  ['"It\'s your kids, Marty! Something\'s gotta be done about your kids!"',['Back to the Future Part II','Back to the Future','Back to the Future Part III','Bill & Ted\'s Excellent Adventure']],
  ['"Dobby never meant to kill! Dobby only meant to maim or seriously injure!"',['Harry Potter and the Chamber of Secrets','Harry Potter and the Deathly Hallows – Part 1','Harry Potter and the Goblet of Fire','Harry Potter and the Prisoner of Azkaban']]]},
 {name:'The yellow round', blurb:'Everything here is yellow.', qs:[
  ['Which football club is nicknamed "the Canaries" and plays in yellow?',['Norwich City','Watford','Oxford United','Burton Albion']],
  ['Which famous white bear wears a yellow scarf?',['Rupert','Paddington','Pudsey','Baloo']],
  ['Gryffindor is red and gold. Which Hogwarts house is black and yellow?',['Hufflepuff','Ravenclaw','Slytherin','Durmstrang']],
  ['What is the name of the yellow Teletubby?',['Laa-Laa','Po','Dipsy','Tinky Winky']],
  ['What shape are the yellow Angry Birds?',['Triangles','Squares','Circles','Diamonds']],
  ['Which of these is a yellow property on the UK Monopoly board?',['Coventry Street','Fleet Street','Bond Street','Pall Mall']],
  ['Who voiced the yellow Looney Tunes bird Tweety from 1942 to 1989?',['Mel Blanc','June Foray','Daws Butler','Billy West']],
  ['Which yellow fruit was given to sailors to prevent scurvy?',['Lemon','Banana','Pineapple','Mango']],
  ['Which Texas city, made famous by a Tony Christie song, is also the Spanish word for yellow?',['Amarillo','Abilene','El Paso','Laredo']]]},
 {name:'Emoji song titles', blurb:'Name the song from the emojis.', emoji:true, qs:[
  ['⏮️ 🎄',['Last Christmas','Christmas Lights','Driving Home for Christmas','Step into Christmas']],
  ['☂️',['Umbrella','Rain on Me','Purple Rain','Singin\' in the Rain']],
  ['🍉 🍬',['Watermelon Sugar','Sugar','Peaches','Sweet but Psycho']],
  ['🔺 🟦 🫵',['Shape of You','Perfect','Thinking Out Loud','Castle on the Hill']],
  ['💃 👑',['Dancing Queen','Dancing on My Own','Dance Monkey','Queen of the Night']],
  ['➡️ ☀️',['Here Comes the Sun','Walking on Sunshine','Sunflower','Good Day Sunshine']],
  ['🔔 🔔 🪨',['Jingle Bell Rock','Rockin\' Around the Christmas Tree','Jingle Bells','Rock Around the Clock']],
  ['😈 🧍',['Bad Guy','Bad Romance','Bad Blood','Smooth Criminal']],
  ['👁️ 🐯',['Eye of the Tiger','Roar','The Final Countdown','We Will Rock You']]]},
 {name:'Synonym films', blurb:'Same meaning, different words. Name the film.', qs:[
  ['The Dame and the Hobo',['Lady and the Tramp','Beauty and the Beast','The Princess and the Frog','The Fox and the Hound']],
  ['One Dozen Enraged Males',['12 Angry Men','The Dirty Dozen','Ocean\'s Twelve','Cheaper by the Dozen']],
  ['The Noise of Melody',['The Sound of Music','The Music Man','School of Rock','Sing']],
  ['Steel Chap',['Iron Man','Man of Steel','The Iron Giant','Tin Cup']],
  ['Brawl Society',['Fight Club','Dead Poets Society','The Breakfast Club','Rumble in the Bronx']],
  ['The Stony Terror Photograph Show',['The Rocky Horror Picture Show','Rocky','The Truman Show','The Greatest Showman']],
  ['The Unlit Cavalier',['The Dark Knight','A Knight\'s Tale','Knight and Day','The Dark Tower']],
  ['Chilled',['Frozen','Ice Age','Cool Runnings','The Day After Tomorrow']],
  ['Absent with the Breeze',['Gone with the Wind','Twister','Gone Girl','Into the Wild']]]},
 {name:'Things you learned at school', blurb:'…or should have.', qs:[
  ['Counting from 1 to 100, how many times do you write the digit 7?',['20','19','11','18']],
  ['What do we call all animals without a backbone?',['Invertebrates','Vertebrates','Arthropods','Molluscs']],
  ['Who was Henry VIII\'s first wife?',['Catherine of Aragon','Anne Boleyn','Catherine Parr','Jane Seymour']],
  ['What is the capital of Poland?',['Warsaw','Kraków','Gdańsk','Wrocław']],
  ['How many stars are on the flag of the USA?',['50','48','52','13']],
  ['Where do wild penguins live?',['The southern hemisphere','The Arctic','Both the Arctic and the Antarctic','Northern Canada']],
  ['Which tapestry shows the Battle of Hastings in 1066?',['The Bayeux Tapestry','The Rouen Tapestry','The Apocalypse Tapestry','The Hastings Tapestry']],
  ['Who wrote Jane Eyre?',['Charlotte Brontë','Emily Brontë','Anne Brontë','Jane Austen']],
  ['What is a group of porcupines called?',['A prickle','A quiver','A spike','A bristle']]]},
 {name:'Christmas around the world', blurb:'Festive facts.', qs:[
  ['In which country is KFC a popular Christmas Day meal?',['Japan','South Korea','The Philippines','Australia']],
  ['Which country gives London the Trafalgar Square Christmas tree every year?',['Norway','Sweden','Denmark','Finland']],
  ['Add up every gift in "The Twelve Days of Christmas". How many are there?',['364','78','144','300']],
  ['What do children in France call Father Christmas?',['Père Noël','Papa Noël','Saint Nicolas','Bonhomme Noël']],
  ['What is the traditional French Christmas log cake called?',['Bûche de Noël','Galette des rois','Pain d\'épices','Kouign-amann']],
  ['Which of Santa\'s reindeer is named after the German word for lightning?',['Blitzen','Donner','Comet','Dasher']],
  ['What were mince pies originally filled with?',['Meat','Apples','Figs','Chestnuts']],
  ['The real Saint Nicholas lived in a town that is now in which country?',['Turkey','Greece','The Netherlands','Finland']],
  ['In which year was the first commercial Christmas card sent in Britain?',['1843','1798','1876','1901']]]},
 {name:'Paris & France', blurb:'You live here. You should know these.', qs:[
  ['How many arrondissements does Paris have?',['20','16','24','12']],
  ['What is the motto of the City of Paris?',['Fluctuat nec mergitur','Liberté, égalité, fraternité','Paris sera toujours Paris','Ad astra per aspera']],
  ['Which river flows through the centre of Paris?',['The Seine','The Marne','The Loire','The Rhône']],
  ['Roughly how tall is the Eiffel Tower today, including its antennas?',['330 m','250 m','410 m','180 m']],
  ['Which Paris museum is in a former railway station?',['Musée d\'Orsay','The Louvre','Centre Pompidou','Musée Rodin']],
  ['France is often called "l\'Hexagone". How many sides does a hexagon have?',['6','5','8','7']],
  ['Which Paris Métro line was the first to run fully driverless?',['Line 14','Line 1','Line 4','Line 7']],
  ['In which year did Paris most recently host the Summer Olympics?',['2024','2020','2016','1924']],
  ['Which Paris cathedral reopened in December 2024 after a fire?',['Notre-Dame','Sacré-Cœur','Saint-Sulpice','Sainte-Chapelle']]]}
];
