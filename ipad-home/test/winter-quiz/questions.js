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
  ['"No, Buzz. I am your father."',['Toy Story 2','Toy Story','Toy Story 3','Lightyear']],
  ['"I\'m watching you, Wazowski. Always watching."',['Monsters, Inc.','Monsters University','Toy Story 2','Inside Out']],
  ['"It\'s so fluffy, I\'m gonna die!"',['Despicable Me','Despicable Me 2','Despicable Me 4','Minions']],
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
 {name:'Odd one out', blurb:'Which one doesn\'t belong? Discuss it first!', qs:[
  ['Four planets. Which is the odd one out?',['Earth','Mercury','Venus','Mars'],'Earth is the only one not named after a Roman god.'],
  ['Four animals. Which is the odd one out?',['Bat','Ostrich','Emu','Kiwi'],'The bat is a mammal that can fly. The others are birds that can\'t.'],
  ['Four southern-hemisphere countries. Which is the odd one out?',['Argentina','Australia','New Zealand','South Africa'],'Argentina is the only one not in the Commonwealth, and the only one where English is not an official language.'],
  ['Four numbers. Which is the odd one out?',['27','25','49','81'],'27 is not a square number (25 = 5×5, 49 = 7×7, 81 = 9×9).'],
  ['Four metals. Which is the odd one out?',['Steel','Gold','Silver','Iron'],'Steel is an alloy (iron mixed with carbon). Gold, silver and iron are elements.'],
  ['Four sea creatures. Which is the odd one out?',['Swordfish','Starfish','Jellyfish','Shellfish'],'The swordfish is the only real fish.'],
  ['Four words. Which is the odd one out?',['Banana','Racecar','Level','Kayak'],'Banana is the only one that is not a palindrome (the same backwards).'],
  ['Four days. Which is the odd one out?',['Sunday','Tuesday','Wednesday','Thursday'],'Tuesday, Wednesday and Thursday are named after Norse gods (Tyr, Woden, Thor). Sunday is named after the Sun.'],
  ['Four countries. Which is the odd one out?',['Switzerland','France','Germany','Italy'],'Switzerland is the only one that does not use the euro.']]},
 {name:'2026: the year in review', blurb:'What happened this year?', qs:[
  ['Who scored the only goal in the 2026 World Cup final?',['Ferran Torres','Lamine Yamal','Mikel Merino','Lionel Messi']],
  ['On 4 July 2026, the USA celebrated which birthday?',['250th','200th','225th','300th']],
  ['Johannes Høsflot Klæbo won a record six golds at the 2026 Winter Olympics. In which sport?',['Cross-country skiing','Biathlon','Ski jumping','Speed skating']],
  ['Which country topped the medal table at the 2026 Winter Olympics in Italy?',['Norway','USA','Italy','Germany']],
  ['Which country won Eurovision 2026 in Vienna?',['Bulgaria','Israel','Romania','Austria']],
  ['In April 2026, the four Artemis II astronauts…',['Flew around the Moon','Landed on the Moon','Flew to Mars and back','Lived on the Moon for a week']],
  ['Which Pixar film hit cinemas in June 2026?',['Toy Story 5','Inside Out 3','Incredibles 3','Cars 4']],
  ['Which city hosted the 2026 Commonwealth Games?',['Glasgow','Birmingham','Edinburgh','Melbourne']],
  ['Pokémon celebrated which birthday in 2026?',['30th','20th','25th','40th']]]},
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
