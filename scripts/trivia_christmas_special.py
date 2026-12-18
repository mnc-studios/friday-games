"""Special Christmas Quiz for Trivia Battle (category 'Christmas Special', 50 questions).
Run to regenerate supabase/migrations/20261218000018_trivia_christmas_special.sql."""
import os, random

CATEGORY = 'Christmas Special'
Q = [
# Films, books and TV
("Easy","In 'Home Alone 2', which city is Kevin lost in?","New York",["Chicago","Paris","London"]),
("Easy","In 'The Polar Express', where is the train heading?","The North Pole",["Lapland","The South Pole","Toyland"]),
("Easy","Who wrote 'How the Grinch Stole Christmas!'?","Dr. Seuss",["Roald Dahl","Charles Dickens","Raymond Briggs"]),
("Medium","In 'It's a Wonderful Life', what is the name of George Bailey's guardian angel?","Clarence",["Gabriel","Henry","Albert"]),
("Medium","Who composed the music for the ballet 'The Nutcracker'?","Tchaikovsky",["Mozart","Beethoven","Vivaldi"]),
("Easy","In 'The Nightmare Before Christmas', Jack Skellington is the king of which place?","Halloween Town",["Christmas Town","Easter Town","Spooky Hollow"]),
("Easy","In 'Love Actually', what job does Hugh Grant's character have?","Prime Minister",["Writer","Teacher","Ambassador"]),
("Easy","In the song and cartoon, what brings Frosty the Snowman to life?","A magic hat",["A carrot nose","A wish on a star","A lump of coal"]),
("Medium","The film 'Die Hard', often called a Christmas film, is set in which city?","Los Angeles",["New York","Chicago","Las Vegas"]),
("Easy","After Marley, how many ghosts visit Scrooge in 'A Christmas Carol'?","Three",["Two","Four","Five"]),
("Medium","Which song is sung in the 1982 animated film 'The Snowman'?","Walking in the Air",["Let It Snow","Winter Wonderland","Frosty the Snowman"]),
("Easy","In 'The Muppet Christmas Carol', which Muppet plays Bob Cratchit?","Kermit the Frog",["Fozzie Bear","Gonzo","Miss Piggy"]),
# Music
("Medium","'Silent Night' was first written in which language?","German",["English","Latin","French"]),
("Easy","Which duo released 'Last Christmas' in 1984?","Wham!",["Pet Shop Boys","Eurythmics","Tears for Fears"]),
("Easy","Who sings 'All I Want for Christmas Is You'?","Mariah Carey",["Whitney Houston","Celine Dion","Kylie Minogue"]),
("Medium","Who sang with The Pogues on 'Fairytale of New York'?","Kirsty MacColl",["Sinéad O'Connor","Annie Lennox","Kate Bush"]),
("Medium","What was the name of the charity supergroup behind 'Do They Know It's Christmas?' in 1984?","Band Aid",["Live Aid","USA for Africa","Comic Relief"]),
("Medium","Which composer wrote 'Messiah', often performed at Christmas?","Handel",["Bach","Haydn","Schubert"]),
# Traditions around the world
("Medium","In Icelandic tradition, how many Yule Lads visit children in the days before Christmas?","13",["7","9","12"]),
("Medium","Krampus, the horned figure who scares naughty children, comes from the folklore of which region?","The Alps",["Scandinavia","Ireland","The Balkans"]),
("Medium","In Italy, which kindly witch brings presents to children on 6 January?","La Befana",["La Strega","Santa Lucia","La Nonna"]),
("Hard","On which date is St Lucia's Day celebrated in Sweden?","13 December",["6 December","21 December","1 December"]),
("Hard","In Mexico, what are the nine nights of processions before Christmas called?","Las Posadas",["Las Mañanitas","La Piñata","El Grito"]),
("Easy","In Australia, Christmas falls in which season?","Summer",["Winter","Autumn","Spring"]),
("Hard","In Catalonia, children 'feed' a smiling log and tap it with sticks so it gives sweets. What is it called?","Tió de Nadal",["Yule Log","Bûche de Noël","Badnjak"]),
("Medium","Which German city's Christkindlesmarkt is one of the world's most famous Christmas markets?","Nuremberg",["Hamburg","Cologne","Munich"]),
("Hard","In the Philippines, what is the star-shaped Christmas lantern called?","Parol",["Farol","Luces","Bituin"]),
("Easy","How many candles are usually placed around a traditional Advent wreath?","Four",["Three","Five","Seven"]),
("Medium","On which date is Epiphany, the traditional end of the twelve days of Christmas?","6 January",["1 January","2 January","12 January"]),
("Hard","Which Swedish town builds a giant straw Christmas goat every year?","Gävle",["Uppsala","Malmö","Kiruna"]),
("Medium","Which ancient Roman festival in December involved feasting and giving gifts?","Saturnalia",["Lupercalia","Floralia","Bacchanalia"]),
# Food and drink
("Medium","Mince pies used to contain which ingredient that most no longer do?","Meat",["Cheese","Fish","Eggs"]),
("Easy","What is the German name for hot mulled wine?","Glühwein",["Schnapps","Weissbier","Kirsch"]),
("Easy","Which festive drink is made from milk, cream, sugar and whipped eggs?","Eggnog",["Mulled wine","Wassail","Snowball"]),
("Medium","In Portugal, which fish is traditionally eaten on Christmas Eve?","Salt cod",["Salmon","Sardines","Tuna"]),
("Medium","Turrón, a Spanish Christmas sweet, is mainly made from almonds and what?","Honey",["Chocolate","Coconut","Maple syrup"]),
("Easy","Gingerbread houses became popular after which fairy tale?","Hansel and Gretel",["Cinderella","Snow White","Little Red Riding Hood"]),
("Easy","What is the classic flavour of a candy cane?","Peppermint",["Strawberry","Cinnamon","Liquorice"]),
("Hard","In Japan, what kind of cake is the traditional Christmas cake?","Strawberry sponge cake",["Fruit cake","Chocolate log","Cheesecake"]),
("Medium","Which spirit is traditionally poured over a Christmas pudding and set alight?","Brandy",["Vodka","Gin","Whisky"]),
# Santa, reindeer and history
("Easy","Not counting Rudolph, how many reindeer pull Santa's sleigh in the classic poem?","Eight",["Six","Nine","Twelve"]),
("Medium","The poem that begins “’Twas the night before Christmas” is usually called what?","A Visit from St. Nicholas",["The Night Before","Santa's Ride","A Christmas Eve Poem"]),
("Easy","Which of these is NOT one of Santa's reindeer?","Sparkle",["Dasher","Prancer","Vixen"]),
("Medium","Santa Claus Village, on the Arctic Circle, is in which Finnish city?","Rovaniemi",["Helsinki","Oulu","Turku"]),
("Hard","Male reindeer usually shed their antlers by early winter. So Santa's antlered reindeer are most likely to be…","Female",["Male","Young males only","A different species"]),
("Medium","Why do robins often appear on British Christmas cards?","Victorian postmen in red uniforms were nicknamed 'robins'",["Robins only sing in December","A robin saved a Christmas tree","They were Queen Victoria's favourite bird"]),
("Hard","Who sent the first commercial Christmas card, in 1843?","Henry Cole",["Charles Dickens","Prince Albert","Queen Victoria"]),
("Medium","Which royal is credited with making the Christmas tree popular in Victorian Britain?","Prince Albert",["Queen Victoria's mother","King George III","King Edward VII"]),
("Hard","Tinsel was first made in the 1600s from strands of which material?","Silver",["Gold","Tin foil","Glass"]),
("Hard","Electric Christmas tree lights were first shown in 1882 by a colleague of which inventor?","Thomas Edison",["Nikola Tesla","Alexander Graham Bell","Michael Faraday"]),
]

if __name__ == '__main__':
    assert len(Q) == 50, len(Q)
    esc = lambda s: s.replace("'", "''")
    best = None
    for seed in range(1, 10000):  # spread the right answer evenly across A–D
        rnd = random.Random(seed); c = [0] * 4
        for d, q, r, w in Q:
            o = [r] + w; rnd.shuffle(o); c[o.index(r)] += 1
        if max(c) - min(c) <= 1: best = seed; break
    rnd = random.Random(best)
    rows = []
    for diff, q, right, wrong in Q:
        opts = [right] + wrong; rnd.shuffle(opts)
        rows.append("('%s', '%s', '%s', array[%s], %d)" % (CATEGORY, diff, esc(q), ', '.join("'%s'" % esc(o) for o in opts), opts.index(right)))
    out = ("-- Trivia Battle: Special Christmas Quiz, %d questions (category '%s'),\n-- generated by scripts/trivia_christmas_special.py\n"
           "insert into public.trivia_questions (category, difficulty, question, options, correct) values\n" % (len(rows), CATEGORY)
           + ',\n'.join(rows) + '\non conflict do nothing;\n')
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, '..', 'supabase', 'migrations', '20261218000018_trivia_christmas_special.sql'), 'w').write(out)
    from collections import Counter
    print(len(rows), 'seed', best, Counter(r.rsplit(', ', 1)[1] for r in rows), Counter(d for d, *_ in Q))
