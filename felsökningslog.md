## [Datum] – [Kort titel på problemet]

**Vad gick fel:**
[Beskriv problemet konkret]

**Varför:**
[Din analys av grundorsaken. Skriv den innan du frågar AI]

**Hur jag löste det:**
[Vad du faktiskt gjorde]

**Vad jag skulle göra annorlunda:**
[Din reflektion – det viktigaste fältet]

**AI (om du frågade):**
[Prompten, vad AI föreslog, vad du ändrade och vad AI missade]



12 NOV
Fiendeturen startar aldrig
Fixad genom att starta den i while-loopen som styr spelet
Glöm ba inte att lägga till det


17 NOV
Crashar slumpmässigt efter att man väljer action.
Det visa sig att när game staget gick till upkeep fanns det inget sätt att komma ut, därför la jag till en linje som skickar vidare spelet när det händer.
Var slarv egentligen, inge mer.



24 NOV
Finns en nolla i effects metoden som inte borde ha en nolla, den bör bytas till x
Var pga att /n kom före texten, inte efter som jag trodde. Ofsettade texten lite för att kompensera.

Råka försöka assigna en array till en ints första position
Assignade hela inten i stället


Kan inte assigna saker till sista raden, tror inte att det är ett problem


26 NOV
test_2D gör något problem som jag inte riktigt förstår, jag tror att jag har något logikfel någonstans. Därför tänker jag skriva om den från grunden med en bättre metod.

8 DEC
Den visar ingen text när spelaren attackerar
Jag fixade genom att lägga till en variabel för text som ska visas
Jag hade bara glömt göra det innan

Nu visas inte vilken stad som är vald
Jag ser att jag fortfarande kan välja städer, bara att jag inte kan se dem. Jag insåg genom att studera varablerna under körning att sidopanelen aldrig övergick till rätt stadie efter attacken, så jag la till det.
Jag hade kommit ihåg att göra det här i den andra funktionen (notify) men inte i den här.


Kan välja option i stats-menyn



14 DEC
Ibland så visas två mappar samtidigt, borde inte kunna ske
Rättelse: Mappen är uppdelad med mellanrum mellan varje line

Det var ett helvete att debugga men nu vet jag att det är handle_effect() som dubblar upp \n

Löste det genom att gå genom line by line tills det scenario där de dubblade n:en lades till och satte in en if-sats som stoppade det


16 DEC
Attackerna visas inte på rätt ställe.
Jag visste redan om detta eftersom att jag nyligen har ändrat kartan, därför är städerna på nya ställen

Löst genom att ändra var attackerna visas


17 DEC
Propaganda fungerar inte pga omstrukturering i koden