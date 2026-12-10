/* Practice run: Monday 7 December, 8:54–8:59 (Paris time). Results show on every board at the end.
   8:54:00 how to play (20 s) · round 1 (100 s) · 15 s results · round 2 (100 s) · 15 s results · 8:58:10 live leaderboard */
const QUIZ = {id:'practice-2026-12-07', title:'Winter Practice Quiz', startAt:'2026-12-07T08:54:00+01:00', hostStart:false, intro:20, play:100, gap:15, bonus:3, showBoard:true};

/* In each question the FIRST option is the correct one — the page shuffles the order. */
const ROUNDS = [
 {name:'Winter wonders', blurb:'Cold-weather facts.', qs:[
  ['At what temperature does water freeze?',['0 °C','−4 °C','4 °C','−10 °C']],
  ['How many sides does a snowflake usually have?',['6','4','5','8']],
  ['Which animal grows a white coat for winter?',['Arctic fox','Red fox','Badger','Hedgehog']],
  ['What is the long winter sleep of animals like dormice called?',['Hibernation','Migration','Incubation','Aestivation']],
  ['Which is the coldest continent?',['Antarctica','Asia','Europe','North America']],
  ['The shortest day of the year is called the winter…?',['Solstice','Equinox','Eclipse','Zenith']],
  ['Roughly when is the shortest day in Paris?',['21 December','1 December','25 December','6 January']],
  ['Balls of ice that fall in thunderstorms are called…?',['Hail','Sleet','Snow','Frost']],
  ['Which bird often appears on British Christmas cards?',['Robin','Blackbird','Sparrow','Wren']]]},
 {name:'Festive fun', blurb:'Celebrations around the world.', qs:[
  ['Which Winter Olympics sport uses stones and brooms?',['Curling','Bobsleigh','Biathlon','Skeleton']],
  ['Which Italian pair hosted the 2026 Winter Olympics?',['Milan and Cortina','Rome and Turin','Venice and Verona','Turin and Bologna']],
  ['Which ballet is set on Christmas Eve?',['The Nutcracker','Swan Lake','Giselle','Coppélia']],
  ['What do people in France eat on Epiphany, 6 January?',['Galette des rois','Bûche de Noël','Pain d\'épices','Stollen']],
  ['Gingerbread houses became popular in which country?',['Germany','Sweden','England','The USA']],
  ['"Feliz Navidad" means Merry Christmas in which language?',['Spanish','Portuguese','Italian','Catalan']],
  ['How many reindeer pull Santa\'s sleigh, including Rudolph?',['9','8','7','12']],
  ['Which red-leaved plant is often given at Christmas?',['Poinsettia','Petunia','Peony','Primrose']],
  ['Advent calendars started in which country?',['Germany','Austria','Denmark','Norway']]]}
];
