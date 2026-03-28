import os
import anthropic
from dotenv import load_dotenv
from datastore import DocumentStore

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SONGS = [
    {"title": "Bohemian Rhapsody", "artist": "Queen", "genre": "Rock", "description": "Epic operatic rock ballad with dramatic tempo changes, complex harmonies, falsetto vocals, and genre-defying structure blending rock, opera, and ballad"},
    {"title": "Blinding Lights", "artist": "The Weeknd", "genre": "Synth-pop", "description": "High energy 80s inspired synth-pop with driving beat, emotional vocals, neon-drenched atmosphere and irresistible chorus"},
    {"title": "Billie Jean", "artist": "Michael Jackson", "genre": "Pop", "description": "Iconic pop track with hypnotic bassline, crisp percussion, paranoid storytelling and smooth danceable groove"},
    {"title": "Hotel California", "artist": "Eagles", "genre": "Rock", "description": "Mysterious rock classic with intricate twin guitar harmonies, dark imagery, slow build and unforgettable guitar solo"},
    {"title": "Shape of You", "artist": "Ed Sheeran", "genre": "Pop", "description": "Catchy pop song with tropical influences, marimba melody, upbeat rhythm and romantic lyrics about attraction"},
    {"title": "Lose Yourself", "artist": "Eminem", "genre": "Hip-hop", "description": "Intense motivational hip-hop anthem with rapid fire rhymes, rock guitar riff, building tension and themes of seizing opportunity"},
    {"title": "Rolling in the Deep", "artist": "Adele", "genre": "Soul", "description": "Powerful soul pop breakup anthem with gospel choir, driving percussion, raw emotional vocals and themes of betrayal and strength"},
    {"title": "Smells Like Teen Spirit", "artist": "Nirvana", "genre": "Grunge", "description": "Explosive grunge anthem with quiet-loud dynamics, distorted guitars, angsty lyrics and raw rebellious energy"},
    {"title": "Stayin Alive", "artist": "Bee Gees", "genre": "Disco", "description": "Classic disco track with infectious falsetto harmonies, funky bassline, upbeat tempo and themes of street survival"},
    {"title": "Watermelon Sugar", "artist": "Harry Styles", "genre": "Pop", "description": "Feel-good summer pop with retro 70s vibe, warm guitar tones, breezy carefree mood and romantic sensory imagery"},
    {"title": "God's Plan", "artist": "Drake", "genre": "Hip-hop", "description": "Laid back hip-hop with minimal trap beat, introspective lyrics about success loyalty and destiny with smooth melodic flow"},
    {"title": "Someone Like You", "artist": "Adele", "genre": "Pop ballad", "description": "Heartbreaking piano ballad about lost love with sparse instrumentation, soaring emotional vocals and bittersweet acceptance"},
    {"title": "Uptown Funk", "artist": "Bruno Mars", "genre": "Funk", "description": "Retro funk party anthem with sharp brass section, tight groove, swagger-filled lyrics and irresistible dancefloor energy"},
    {"title": "Lean On", "artist": "Major Lazer", "genre": "Electronic", "description": "Global electronic pop with dancehall influences, pulsing beat, soaring female vocals and themes of support and togetherness"},
    {"title": "Shallow", "artist": "Lady Gaga and Bradley Cooper", "genre": "Country pop", "description": "Emotional country pop duet with raw vulnerability, acoustic guitar build, powerful climax and themes of emotional depth and connection"},
    {"title": "Bad Guy", "artist": "Billie Eilish", "genre": "Electropop", "description": "Dark minimalist electropop with whispery vocals, punchy bass drop, playful menacing tone and subversive pop sensibility"},
    {"title": "Happier", "artist": "Marshmello ft Bastille", "genre": "Electronic", "description": "Bittersweet electronic pop about selfless love with emotional lyrics, uplifting drop and blend of happiness and heartbreak"},
    {"title": "Old Town Road", "artist": "Lil Nas X", "genre": "Country rap", "description": "Genre-blending country rap with banjo sample, trap hi-hats, cowboy imagery and record breaking cultural crossover appeal"},
    {"title": "Thinking Out Loud", "artist": "Ed Sheeran", "genre": "Soul pop", "description": "Romantic soul pop ballad with smooth guitar, Motown influences, timeless love lyrics and warm intimate atmosphere"},
    {"title": "Rockstar", "artist": "Post Malone", "genre": "Hip-hop", "description": "Dark moody hip-hop with rock influences, melodic flow, themes of fame excess and loneliness wrapped in hazy atmospheric production"},
    {"title": "Levitating", "artist": "Dua Lipa", "genre": "Disco pop", "description": "Euphoric disco pop with glittery synths, infectious groove, celestial love imagery and unstoppable dancefloor energy"},
    {"title": "As It Was", "artist": "Harry Styles", "genre": "Indie pop", "description": "Melancholic indie pop with driving synth beat, introspective lyrics about change and loneliness wrapped in upbeat production"},
    {"title": "Stay", "artist": "The Kid LAROI and Justin Bieber", "genre": "Pop", "description": "High tempo pop with emotional intensity, guitar-driven production, themes of relationship anxiety and urgent pleading vocals"},
    {"title": "Peaches", "artist": "Justin Bieber", "genre": "R&B", "description": "Smooth laid-back R&B with funk influences, warm summer vibes, grateful romantic lyrics and effortless melodic flow"},
    {"title": "drivers license", "artist": "Olivia Rodrigo", "genre": "Pop ballad", "description": "Devastating teenage heartbreak ballad with raw diary-like lyrics, cinematic production and emotional vocal performance"},
    {"title": "good 4 u", "artist": "Olivia Rodrigo", "genre": "Pop punk", "description": "Explosive pop punk breakup anthem with distorted guitars, sarcastic lyrics and fierce youthful energy"},
    {"title": "Montero", "artist": "Lil Nas X", "genre": "Pop", "description": "Bold provocative pop with flamenco guitar, trap influences, confident queer self-expression and cinematic production"},
    {"title": "Save Your Tears", "artist": "The Weeknd", "genre": "Synth-pop", "description": "80s synth-pop with melancholic undertones, catchy chorus, themes of emotional distance and regret wrapped in glossy production"},
    {"title": "Butter", "artist": "BTS", "genre": "K-pop", "description": "Slick confident K-pop with funky brass, smooth choreography-ready beat and playful charming energy"},
    {"title": "Permission to Dance", "artist": "BTS", "genre": "K-pop", "description": "Joyful uplifting K-pop anthem celebrating freedom of expression with sign language inspired choreography and feel-good energy"},
    {"title": "Heat Waves", "artist": "Glass Animals", "genre": "Indie pop", "description": "Dreamy indie pop with hazy atmosphere, nostalgic longing, slow burning groove and introspective lyrics about missing someone"},
    {"title": "Easy On Me", "artist": "Adele", "genre": "Pop ballad", "description": "Sparse emotional piano ballad asking for understanding and forgiveness with mature reflective lyrics and Adele's signature powerhouse vocals"},
    {"title": "Astronomy", "artist": "Conan Gray", "genre": "Indie pop", "description": "Bittersweet indie pop about growing apart from a childhood friend with celestial metaphors and sweeping orchestral production"},
    {"title": "Cruel Summer", "artist": "Taylor Swift", "genre": "Synth-pop", "description": "Pulsating synth-pop about secret romance with infectious bridge, soaring chorus and summer tension that explodes into joy"},
    {"title": "Anti-Hero", "artist": "Taylor Swift", "genre": "Pop", "description": "Confessional pop about self-doubt and insecurities with dark humor, catchy hook and vulnerable introspective songwriting"},
    {"title": "Flowers", "artist": "Miley Cyrus", "genre": "Pop", "description": "Empowering self-love anthem with disco influences, confident vocals and themes of moving on and finding independence"},
    {"title": "Unholy", "artist": "Sam Smith and Kim Petras", "genre": "Dark pop", "description": "Dark provocative pop with gothic cabaret atmosphere, hypnotic beat and themes of infidelity and moral transgression"},
    {"title": "About Damn Time", "artist": "Lizzo", "genre": "Funk pop", "description": "Euphoric funk pop self-empowerment anthem with disco flair, joyful energy and themes of overcoming anxiety and celebrating yourself"},
    {"title": "Golden Hour", "artist": "JVKE", "genre": "Pop", "description": "Romantic cinematic pop with piano-driven melody, warm production and vivid imagery of falling in love at sunset"},
    {"title": "Essence", "artist": "Wizkid ft Tems", "genre": "Afrobeats", "description": "Smooth Afrobeats love song with hypnotic rhythm, breathy vocals, and irresistible laid-back groove celebrating natural beauty"},
    {"title": "Jerusalema", "artist": "Master KG", "genre": "Afro house", "description": "Global Afro house phenomenon with uplifting gospel energy, infectious dance rhythm and spiritual themes of home and guidance"},
    {"title": "Dynamite", "artist": "BTS", "genre": "Disco pop", "description": "Retro disco pop celebration with funky bassline, carefree energy, English lyrics and bright optimistic message of joy"},
    {"title": "Mood", "artist": "24kGoldn ft iann dior", "genre": "Pop punk", "description": "Short punchy pop punk with emotional lyrics about relationship drama, catchy hook and Gen Z attitude"},
    {"title": "Astronaut in the Ocean", "artist": "Masked Wolf", "genre": "Hip-hop", "description": "Brooding hip-hop with dark introspective lyrics about mental health struggles, atmospheric production and raw emotional honesty"},
    {"title": "Therefore I Am", "artist": "Billie Eilish", "genre": "Electropop", "description": "Minimalist electropop with cocky self-assured lyrics, sparse beat and Billie's signature breathy delivery dismissing haters"},
    {"title": "Positions", "artist": "Ariana Grande", "genre": "R&B", "description": "Smooth sensual R&B with trap influences, soft intimate vocals and themes of devotion and flexibility in love"},
    {"title": "34+35", "artist": "Ariana Grande", "genre": "R&B", "description": "Playful cheeky R&B with jazz-influenced production, clever wordplay and confident expression of romantic desire"},
    {"title": "Telepatia", "artist": "Kali Uchis", "genre": "Latin R&B", "description": "Dreamy bilingual R&B with warm Latin rhythms, ethereal vocals and themes of deep romantic connection across distance"},
    {"title": "Hawai", "artist": "Maluma", "genre": "Reggaeton", "description": "Smooth reggaeton with mellow tropical vibes, storytelling about an ex moving on and bittersweet emotional undertones"},
    {"title": "DÁKITI", "artist": "Bad Bunny and Jhay Cortez", "genre": "Reggaeton", "description": "Infectious reggaeton trap with seductive flow, minimalist production and irresistible late night romantic energy"},
    {"title": "Tusa", "artist": "KAROL G and Nicki Minaj", "genre": "Latin pop", "description": "High energy Latin pop about moving on after heartbreak with danceable beat, girl power energy and bilingual lyrics"},
    {"title": "Con Calma", "artist": "Daddy Yankee and Snow", "genre": "Reggaeton", "description": "Playful reggaeton remix of 90s classic with tropical rhythm, carefree summer energy and infectious chorus"},
    {"title": "Despacito", "artist": "Luis Fonsi ft Daddy Yankee", "genre": "Reggaeton", "description": "Global reggaeton smash with slow sensual rhythm, tropical guitar, romantic Spanish lyrics and massive crossover appeal"},
    {"title": "I Ain't Worried", "artist": "OneRepublic", "genre": "Pop", "description": "Breezy carefree pop with acoustic guitar, upbeat rhythm and feel-good lyrics about living in the moment without stress"},
    {"title": "Running Up That Hill", "artist": "Kate Bush", "genre": "Art pop", "description": "Haunting art pop classic with tribal drums, synthesizers, ethereal vocals and themes of gender empathy and divine bargaining"},
    {"title": "Take On Me", "artist": "a-ha", "genre": "Synth-pop", "description": "Iconic 80s synth-pop with soaring falsetto, catchy melodic hook and romantic storyline blending pencil sketch animation world"},
    {"title": "Africa", "artist": "Toto", "genre": "Soft rock", "description": "Atmospheric soft rock with lush production, exotic percussion, nostalgic yearning and timeless melody that defined an era"},
    {"title": "Mr Brightside", "artist": "The Killers", "genre": "Indie rock", "description": "Anthemic indie rock about jealousy and obsession with driving guitar riff, energetic build and emotionally raw confessional lyrics"},
    {"title": "Seven Nation Army", "artist": "The White Stripes", "genre": "Garage rock", "description": "Minimalist garage rock with unforgettable bass-like guitar riff, primal drumming and stripped back intensity that became a global anthem"},
    {"title": "Creep", "artist": "Radiohead", "genre": "Alternative rock", "description": "Vulnerable alternative rock about feeling like an outsider with quiet verse explosive chorus dynamic and deeply relatable alienation"},
    {"title": "Wonderwall", "artist": "Oasis", "genre": "Britpop", "description": "Iconic Britpop with jangly acoustic guitar, hopeful romantic lyrics and anthemic singalong chorus that defined 90s British music"},
    {"title": "Everlong", "artist": "Foo Fighters", "genre": "Alternative rock", "description": "Intense alternative rock love song with open tuning guitar, emotional urgency, quiet loud dynamics and Dave Grohl's passionate delivery"},
    {"title": "Black", "artist": "Pearl Jam", "genre": "Grunge", "description": "Devastating grunge ballad about lost love with Eddie Vedder's raw emotional baritone, sparse acoustic guitar and overwhelming sense of grief"},
    {"title": "Under the Bridge", "artist": "Red Hot Chili Peppers", "genre": "Alternative rock", "description": "Introspective alternative rock about loneliness and connection with beautiful guitar melody, emotional vulnerability and themes of belonging"},
    {"title": "Come as You Are", "artist": "Nirvana", "genre": "Grunge", "description": "Hypnotic grunge track with watery guitar riff, contradictory lyrics about authenticity and Kurt Cobain's signature soft-loud vocal dynamic"},
    {"title": "Wish You Were Here", "artist": "Pink Floyd", "genre": "Progressive rock", "description": "Melancholic progressive rock tribute with acoustic guitar opening, themes of absence and disconnection and deeply philosophical lyrics"},
    {"title": "Comfortably Numb", "artist": "Pink Floyd", "genre": "Progressive rock", "description": "Psychedelic progressive rock epic with two legendary guitar solos, themes of emotional detachment and dreamlike atmospheric production"},
    {"title": "Stairway to Heaven", "artist": "Led Zeppelin", "genre": "Classic rock", "description": "Iconic classic rock epic building from delicate acoustic fingerpicking to thunderous electric climax with mystical poetic lyrics"},
    {"title": "Sweet Child O Mine", "artist": "Guns N Roses", "genre": "Hard rock", "description": "Hard rock classic with Slash's iconic melodic guitar riff, Axl Rose's distinctive vocals and soaring emotional intensity"},
    {"title": "Don't Stop Believin", "artist": "Journey", "genre": "Arena rock", "description": "Quintessential arena rock anthem with piano intro, powerful chorus, themes of hope and perseverance and massive singalong energy"},
    {"title": "Livin on a Prayer", "artist": "Bon Jovi", "genre": "Glam metal", "description": "Glam metal power anthem about working class struggle with talk box guitar, massive chorus and uplifting themes of perseverance"},
    {"title": "Jump", "artist": "Van Halen", "genre": "Hard rock", "description": "Hard rock party classic with signature synthesizer hook, Eddie Van Halen's guitar mastery and infectious optimistic energy"},
    {"title": "Born to Run", "artist": "Bruce Springsteen", "genre": "Rock", "description": "Epic rock anthem about escaping small town life with wall of sound production, saxophone, cinematic scope and American working class themes"},
    {"title": "Purple Rain", "artist": "Prince", "genre": "R&B rock", "description": "Majestic R&B rock ballad with gospel choir, extended guitar solo, themes of love and transcendence and Prince's otherworldly vocal range"},
    {"title": "When Doves Cry", "artist": "Prince", "genre": "Funk", "description": "Innovative funk pop with no bass line, psychedelic production, introspective relationship lyrics and Prince's genre-defying creativity"},
    {"title": "Sign O the Times", "artist": "Prince", "genre": "R&B", "description": "Socially conscious R&B with sparse production, spoken word delivery and unflinching examination of societal problems and human suffering"},
    {"title": "Super Freak", "artist": "Rick James", "genre": "Funk", "description": "Classic funk with irresistible groove, playful provocative lyrics, punchy horns and infectious energy that defined an era"},
    {"title": "Le Freak", "artist": "Chic", "genre": "Disco", "description": "Disco funk classic with Norman Whitfield's smooth guitar, driving rhythm section and euphoric dancefloor energy that defined the genre"},
    {"title": "September", "artist": "Earth Wind and Fire", "genre": "Funk soul", "description": "Joyful funk soul celebration with brass fanfare, infectious do-you-remember hook and irresistible energy that makes everyone smile"},
    {"title": "Get Lucky", "artist": "Daft Punk ft Pharrell", "genre": "Disco funk", "description": "Retro disco funk revival with Nile Rodgers guitar, smooth Pharrell vocals and timeless groove celebrating night time music and connection"},
    {"title": "One More Time", "artist": "Daft Punk", "genre": "French house", "description": "Euphoric French house anthem with pitched up vocals, massive synthesizer build and overwhelming sense of celebration and musical joy"},
    {"title": "Around the World", "artist": "Daft Punk", "genre": "Electronic", "description": "Hypnotic electronic dance track with repetitive hook, funky bass and robotic groove that turns minimalism into pure dancefloor magic"},
    {"title": "Sandstorm", "artist": "Darude", "genre": "Trance", "description": "Iconic trance anthem with instantly recognizable synth melody, massive build and drop, euphoric energy and cultural phenomenon status"},
    {"title": "Blue", "artist": "Eiffel 65", "genre": "Eurodance", "description": "Quirky Eurodance classic with catchy nonsense chorus, synthesizer melody and irresistibly fun energy that became a global phenomenon"},
    {"title": "Freed from Desire", "artist": "Gala", "genre": "Eurodance", "description": "Euphoric Eurodance with soaring female vocals, gospel influences and uplifting message about love transcending material desire"},
    {"title": "Chandelier", "artist": "Sia", "genre": "Pop", "description": "Emotionally devastating pop about alcoholism and self-destruction with extraordinary vocal acrobatics, soaring chorus and raw confessional honesty"},
    {"title": "Elastic Heart", "artist": "Sia", "genre": "Art pop", "description": "Powerful art pop about emotional resilience and survival with tribal percussion, anthemic chorus and Sia's signature howling vocal style"},
    {"title": "Titanium", "artist": "David Guetta ft Sia", "genre": "Electronic pop", "description": "Uplifting electronic pop anthem about emotional invincibility with powerful Sia vocals, driving EDM production and themes of strength"},
    {"title": "Wake Me Up", "artist": "Avicii", "genre": "Electronic folk", "description": "Groundbreaking electronic folk fusion with banjo, gospel choir, EDM drop and themes of self-discovery and finding your place in the world"},
    {"title": "Levels", "artist": "Avicii", "genre": "Progressive house", "description": "Euphoric progressive house built around Etta James sample with joyful energy, massive build and drop and feeling of pure musical ecstasy"},
    {"title": "Animals", "artist": "Martin Garrix", "genre": "Big room house", "description": "Massive big room house with primal energy, thunderous drop, aggressive synths and overwhelming festival dancefloor power"},
    {"title": "Clarity", "artist": "Zedd ft Foxes", "genre": "Electronic pop", "description": "Emotional electronic pop about a turbulent relationship with orchestral elements, powerful female vocals and bittersweet romantic themes"},
    {"title": "Midnight City", "artist": "M83", "genre": "Synthwave", "description": "Cinematic synthwave with soaring saxophone, nostalgic 80s atmosphere, shimmering synths and epic emotional scope evoking late night city drives"},
    {"title": "Pursuit of Happiness", "artist": "Kid Cudi", "genre": "Alternative hip-hop", "description": "Introspective alternative hip-hop about searching for meaning with dreamy production, sung vocals and themes of loneliness and self-medication"},
    {"title": "HUMBLE", "artist": "Kendrick Lamar", "genre": "Hip-hop", "description": "Stark minimalist hip-hop with aggressive piano stabs, confident Kendrick delivery and sharp social commentary on ego and authenticity"},
    {"title": "DNA", "artist": "Kendrick Lamar", "genre": "Hip-hop", "description": "Explosive hip-hop with rapid fire flow, layered samples, themes of identity and heritage and showcasing Kendrick's technical mastery"},
    {"title": "SICKO MODE", "artist": "Travis Scott", "genre": "Hip-hop", "description": "Genre-defying hip-hop epic with multiple beat switches, dark trippy atmosphere, celebrity cameos and maximalist trap production"},
    {"title": "Mask Off", "artist": "Future", "genre": "Trap", "description": "Hypnotic trap with haunting flute sample, Future's melodic mumble flow and themes of street life and substance that defined an era"},
]


def song_to_text(song: dict) -> str:
    """Convert a song dict to a rich text description for embedding."""
    return f"{song['title']} by {song['artist']} — {song['genre']} — {song['description']}"


def build_index(store: DocumentStore, index_path: str = "index.json"):
    """Embed all songs and save the index."""
    print(f"Building music index for {len(SONGS)} songs...\n")
    for song in SONGS:
        text = song_to_text(song)
        store.add_document(text, metadata={"title": song["title"], "artist": song["artist"], "genre": song["genre"]})
    store.save(index_path)
    print("\nMusic index built!")


def recommend(store: DocumentStore, query: str, top_k: int = 5) -> str:
    """Find similar songs and use Claude to explain the recommendations."""
    results = store.search(query, top_k=top_k)

    context = "\n".join([
        f"- {r['metadata']['title']} by {r['metadata']['artist']} ({r['metadata']['genre']}) — similarity: {r['score']:.2f}"
        for r in results
    ])

    prompt = f"""You are a passionate music recommendation expert.

A user is looking for: "{query}"

Based on semantic similarity search, these songs were found:
{context}

Explain why each song matches what the user is looking for. Be specific about musical qualities, mood, energy, and style. Keep it conversational and enthusiastic like a knowledgeable music-loving friend making personalized recommendations."""

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=800,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text.strip()