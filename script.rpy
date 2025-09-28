define e = Character("Eileen", color= "#db7093")

define n = Character("Narrator", color= "#ff69b4")

define m = Character ("Mother",color= "#ff69")

define v = Character ("village", color= "#8770db" ) 

define j = Character ("jinho")

define s = Character ("surivor1")

define s2 = Character ("survivor2")

default Elieen_points = 0

label start:

    scene bg kingdom

    n "In Oriuen, memories are not just thoughts they are threads that weave reality."

    n "Their family once belonged to the Order of Weavers, guardians who protected the flow of the memory systems and magic in Oriuen.The Order of Weavers guarded this fragile balance, until"
    
    scene bg

    n "the OCN came… and burned it to ash."

    scene bg

    m "O, listen to me. They will come for you. This mark will protect you."
    
    m "One day, it will awaken, but it will cost you everything."
    
menu:
    "I'll be strong. Even if you forget me.":
        $ Elieen_points += 10
   
    "Mama, I'm scared. Don't leave me.":
        "Mama, I'm scared. Don't leave me."
        $ Elieen_points -= 100

m "I'm sorry..."

n "From that night on, O's mother could no longer remember her."
    
n "she was carried off by strangers, pitied but never loved."

v "That's the girl whose mother forgot her..."
    
v "Cursed blood. Best to stay away."
   
menu:
    "Ignore them silently":
        "Ignore them silently"
        jump ignore
        $ Elieen_points += 10


    "Confront the whisperers":
        "Confront the whisperers"
        jump conforts

    "Hide and cry.":
        "Hide and cry."
        jump hide_n_cry

label ignore:
    n "earned a mysterious reputation"
    jump next_stuff

label conforts:
    e "DONT SAY THOSE WORDS, YOU DONT KNOW WHAT I BEEN THROUGH"
    "earned a feared reputation"
    jump next_stuff

label hide_n_cry:
    n "Villagers laughed"
    n " Earned a pitied reputation"
    jump next_stuff

label next_stuff:
n "Years pass. A Hollow raid tears through the outskirts."

n "Your friend Jinho lies bleeding"

j "O... I don't want to die.."
    
n " You have to Sacrifice a memory quick!"

menu: 
    " First cooked meal":
        " you have unlocked a new power!"
        "healing weave"
        jump cooked_meal
        $ Elieen_points += 10

    " Sixth birthday":
        "You have unlocked a new power!"
        "defensive barrier"
        jump birthday

    "Refuse to sacrifice":
        "you have unlocked a new trait!"
        "Ruthless"
        jump refuse_to_sacrifice

label cooked_meal:
    n "jinho lived but the MC no longer remembered why they cared so much abt their friendship. Their bond felt hollow. Jinho looked at the MC with tears, realizing the price she had to pay. Jihon left soon after, unable to bear the guilt.
From then on, the MC learned that magic is not a gift it is a wound that never closes."

label birthday:
    n " You lost some memories from the past that can't fill your void, but you and Jinho's friendship remained strong!"
    $ Elieen_points += 10

label refuse_to_sacrifice:
    n " Jinho dies"
return

label next_next_stuff:
    n "The choice echoes through you. The price is paid, whether you chose it or not."

    j "You... you gave something up. I can see it in you."
        
    n "He walks away burdened by guilt."

    n "At seventeen, the lumei flares brighter each night. Dreams whisper: 'Give to gain.' 'Lose to grow."

    v "Weaver child! Save us PLEASE!"

    n " To save them you will have to sacrifce something imnport to you"

    n "this time yu will not save them with memories, but with emotions"

menu:
    "Safety":
        "you have unlocked a new power!"
        "Flame sheield"
        jump safety

    "Love":
        "You have unlocked a new power!"
        "Firestorm"
        jump love
        $ Elieen_points += 10

    "Mercy":
        "You have unlocked something new!"
        "Hollowslayer"
        jump mercy
        $ Elieen_points += 40

    "refuse to sacrife":
        "You earned a new trait"
        "Coward"
        jump refuse
        
label safety:
    n "The Hollow creatures were killed, but the MC was left with emptiness where comfort used to live."
    jump next_next_next_stuff

label love:
    n "You saved everyone, but you forgot why you cared so much about being a hero"
    "Villian pathway"
    jump next_next_next_stuff


label mercy:
    "You fearlessly slayed the OCN's earning a lot of new ablities"
    jump next_next_next_stuff


label refuse: 
return

label next_next_next_stuff:
    n "Ash settles. The survivors call you savior or cursed. The world watches"

    s " He saved us!"

    s2 "No!Shes a curse!"

    n "The broken Loom of Oriuen appears in a dream — threads like spidery veins across the night"

    n "The Loom unravels. To weave again, you must bleed again."

menu:
    "Touch the loom (Weaver's Sight, forget mother's face)":
        "You unlocked weavers"
        jump loom_touched
    
    "Refuse the loom (mark destabilizes)":
        "you unlocked a new trait"
        "Unstable mark"
        jump loom_not_touched

    "Break part of the loom (Dark Weaver path)":
        "You unlocked a new trait!"
        "Godlike Blood"
        jump loom_part
 
n "End of chapter one: THANK YOU FOR PLAYING!"
return

    