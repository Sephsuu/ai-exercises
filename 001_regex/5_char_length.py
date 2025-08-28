import re

text = "In the bustling heart of the city, where towering skyscrapers stretch high into the clouds and the streets never seem to sleep, countless stories unfold every single day. People rush to their destinations with coffee cups in hand, taxis weave through endless streams of vehicles, and street vendors call out their prices while offering snacks that fill the air with a mix of sweet and savory aromas. Amid all the chaos, there are those who pause to admire the details others often miss—the intricate carvings on old buildings, the way sunlight reflects off glass windows, or even the laughter of a child echoing against the concrete walls. The city is alive with contrasts: wealth and poverty, old traditions and modern innovations, solitude in the middle of crowds, and silence within the noise. Each passerby carries an untold history, a lifetime of memories and dreams, intersecting briefly with strangers before moving on. It’s easy to get lost in the rhythm of such a place, where every corner offers something new yet familiar, where moments of beauty hide within the ordinary, and where the story of humanity continues to write itself in every step, word, and glance exchanged among millions of people who call it home."

patterns = [
    r"\b\w{5}\b",

    r"\ba\w{4}\b",

    r"\b[A-Z]\w*",
]

regex = re.findall(patterns[2], text)

print(regex)