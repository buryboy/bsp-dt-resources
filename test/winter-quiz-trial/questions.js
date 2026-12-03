/* Tutor trial (Monday): 5 minutes, 2 rounds. Started from the host page, not the clock.
   30 s how to play · round 1 (2 min) · 15 s results · round 2 (2 min) · 15 s results = 5 min */
const QUIZ = {id:'tutor-trial', title:'Tutor Trial Quiz', hostStart:true, intro:30, play:120, gap:15, bonus:3};

/* In each question the FIRST option is the correct one — the page shuffles the order. */
const ROUNDS = [
 {name:'Christmas films', blurb:'Festive film trivia.', qs:[
  ['In Home Alone, which city does Kevin\'s family fly to?',['Paris','London','New York','Chicago']],
  ['What is the name of the Grinch\'s dog?',['Max','Buddy','Rex','Duke']],
  ['In Elf, which city does Buddy travel to in search of his dad?',['New York','Chicago','Boston','Seattle']],
  ['In The Polar Express, what is the first gift of Christmas?',['A sleigh bell','A teddy bear','A golden ticket','A snow globe']],
  ['Who played Kevin in Home Alone?',['Macaulay Culkin','Elijah Wood','Daniel Stern','Joe Pesci']],
  ['In Frozen, what is the name of the reindeer?',['Sven','Olaf','Kristoff','Hans']],
  ['In The Nightmare Before Christmas, Jack Skellington is king of which town?',['Halloween Town','Christmas Town','Spooky Town','Pumpkin Town']],
  ['In Arthur Christmas, which department does Arthur work in?',['Letters','Wrapping','Sleigh maintenance','Reindeer care']],
  ['In A Christmas Carol, how many ghosts visit Scrooge after Marley?',['3','2','4','5']]]},
 {name:'Mixed bag', blurb:'A bit of everything.', qs:[
  ['How many hearts does an octopus have?',['3','1','2','8']],
  ['Which planet has the most known moons?',['Saturn','Jupiter','Uranus','Neptune']],
  ['Which letter does not appear in the name of any US state?',['Q','X','Z','J']],
  ['What colour is a polar bear\'s skin?',['Black','White','Pink','Grey']],
  ['How many minutes are there in a day?',['1,440','1,240','1,400','2,400']],
  ['The croissant is thought to have come from a pastry from which country?',['Austria','France','Germany','Hungary']],
  ['What is the largest organ of the human body?',['The skin','The liver','The lungs','The brain']],
  ['Which instrument usually has 88 keys?',['Piano','Church organ','Harpsichord','Accordion']],
  ['What does "www" stand for in a web address?',['World Wide Web','Wide World Web','World Web Wide','Web World Wide']]]}
];
