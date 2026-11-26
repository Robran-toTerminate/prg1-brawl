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