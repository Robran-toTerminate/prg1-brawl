# Faserna

Du dokumenterar Brawl mot teknikutvecklingsprocessens sex faser, samma som vi gick igenom
tillsammans på Textäventyret. Skillnaden är att du nu gör det själv, och medan du jobbar. Skriv
datum vid det du fyller i. Det här är underlaget i teknik.

Några meningar per fas räcker. Ärliga svar är bättre än snygga: hoppade du över en fas, skriv det
och vad det ledde till.

## Identifiera behov

Vem ska spela, och vad ska spelet klara? Vad gör att någon vill spela en gång till?

Den som är interesserad av krigsspel ska spela, spelet ska klara av att kräva lite strategi från användaren. Att man antingen förlorar eller vill testa på en ny strategi.

## Undersöka

Titta på minst ett annat spel med turer, i en terminal, på mobilen eller ett brädspel. Vad tar du
med dig, och vad gör du inte likadant?

Jag tar med mig från förra fighting-spelet att det är viktigt med en tutorial och ska inte göra lika många animationer då de tog upp väldigt många rader.
Jag ska också göra display-delen bredare då det här spelet behöver visa mer information

## Förslag

Hänvisa till din plan i planering.md. Vilken idé valde du bort, och varför?

Planen i början var att göra något slags spel i rymden, men jag visste inte hur man kunde göra det interesannt. Därför flyttade jag ned den till jorden. Grejen som jag försökte integrera var ett valsystem som inte ser ut likadant som i förra spelet.


Jag ändrade att man kan attackera sina egna städer till att man kan utföra propaganda. Det känns mer användbart och gör att man får mer användning för pengar.

## Konstruera

Hur växte spelet fram? Peka på några commits. Vilket kort tog längst tid?

Jag började såklart med att få in den huvudsakliga gameplay-loopen medan jag fortfarande hade framtiden i åtanke. Eftersom att jag visste att jag ville lägga till effekter i framtiden så gjorde jag så att hela display-en printades med en sträng. 

I "Grunderna (variabler)" såg jag till att varje stad hade all data som den behövde. Jag satte in stadens data i klasser eftersom att jag inte ville smutsa ner filen, det gjorde även att jag enkelt kunde lägga till fler städer i framtiden.

Väljsystemet är väldigt viktigt för det här programmet, så jag gjorde det väldigt tidigt. 

"Handle_command metod" introducerade spelets hjärta, handle_command metoden. Den tar in en stad och en action och utför actionen på den staden. Viktigt att notera att både fienden och spelaren kan använda denna. Det gör att enemie_logic metodernma var enkla att skapa.
Det gjorde också att jag enkelt kunde koppla ihop input-funktionen med logiken.

Ett tag senare lade jag in effekter. Det handlar om att ha ett rutnät av arrays som beskriver nuvarande effekts. och en funktion som tar in hela displayen och ändrar vissa av karaktärerna i strängen baserat på rutnätet. Den här delen gav mig en hel del problem, men eftersom att den är separat från logiken kunde jag enkelt isolera problemen utan att förstöra resten av koden.


En av de sista sakerna jag lade till var färger och jag gjorde på ett liknande sätt till effekterna. Jag har ett rutnät som beskriver färger och där en färg ska finnas i texten lägger jag till rätt färgs kod.
Eftersom att den är en individuell funktion kunde jag också stänga av och sätta på den med en enkel bool och if-sats.




Allra sist fixade jag in title-cardet och intelegentare fiender. Jag gjorde MK2 eftersom att jag inte ville att det skulle gå att cheesa spelet. MK3 däremot var bara för skojs-skull.




## Testa

Hur testade du att spelet fungerar? Vad hände när någon annan spelade det?

Utöver att själv spela spelet så frågade jag några av dem andra att spela spelet. Då insåg jag några viktiga problem. Jag märkte att det var väldigt svårt att förstå hur man kontrollerade markören (man behövde skriva "w" och "s"). Some ett resultat skrev jag in en kort tutorial i stats menyn. 

Sedan såg jag att de skrev in w och s, men eftersom att de var i stats menyn så hände ingenting. Då gjorde jag så att w och s tog ut en ur stats menyn.

Därefter skrev de w, men inget hände eftersom att de redan var vid den första staden. Då gjorde jag så att om man försöker gå upp vid översta så rullar den tillbaka till nedersta.



När kontrollerna väl var kommunicerade började Alexander spela, genom att spamma enter. Tyvär, på grund av att fienden var så dålig på spelet kunde den strategin vinna relativt enkelt. Efter den incidenten skapade jag smartare fiender, men behöll den värre versionen ändå som ett alternativ.


## Revidera

Vad ändrade du efter att ha testat eller lärt dig något nytt? Skriv vad, när och varför.

Insåg att det är ganska svårt att förstå vad som händer, så lägger till ord i side-panel som förklarar via notify() metoden. Den gjorde så att jag varsomhelst kunde lägga in förklarande text.

Jag nämnde mycket av det här i testa sektionen.