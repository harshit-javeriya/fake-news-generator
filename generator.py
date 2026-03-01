# importing "RANDOM" module
import random

# Create Headline classes
names = [
    "Harshit",
    "Yuvraj",
    "Vishal",
    "Mohit",
    "Sahil",
    "Aarav",
    "Vivaan",
    "Ananya",
    "Priya",
    "Riya",
    "Kabir",
    "Arjun",
    "Ishaan",
    "Meera",
    "Diya",
    "Rahul",
    "Sneha",
    "Karan",
    "Neha",
    "Rohan",
    "Amit",
    "Sanya",
    "Tanya",
    "Aditya",
    "Krishna",
    "Elon",
    "Sophia",
    "Liam",
    "Olivia",
    "Noah",
    "Emma",
    "William",
    "James",
    "Isabella",
    "Mia",
    "Benjamin",
    "Lucas",
    "Charlotte",
    "Amelia",
    "A random uncle",
    "That one friend",
    "The neighborhood kid",
    "The class topper",
    "The WiFi technician",
    "The chaiwala",
    "The gym bro",
    "The silent kid",
    "The overconfident guy",
    "The mysterious person"
]

tech = [
    "Builds an AI that only replies 'bro what?' to every question.",
    "Tries to install Windows on a toaster and blames Bill Gates.",
    "Spends 6 hours debugging and realizes the laptop was off.",
    "Launches a crypto coin backed by emotional damage.",
    "Creates a startup that delivers WiFi in tiffin boxes.",
    "Updates the app and removes the only feature people liked.",
    "Invents a phone with 7 cameras but forgets to add storage.",
    "Trains ChatGPT to do homework and ends up learning instead.",
    "Builds a robot that refuses to work on Mondays.",
    "Accidentally deploys code to production on the first day.",
    "Creates a password so strong even he forgets it.",
    "Starts a tech podcast but only talks about Maggi recipes.",
    "Buys a gaming laptop to open Excel faster.",
    "Develops an app that reminds you to drink water but crashes when thirsty.",
    "Claims dark mode increases intelligence by 47 percent."
]
sports = [
    "Misses an open goal and blames gravity for betrayal.",
    "Celebrates before scoring and forgets the ball.",
    "Challenges the referee to rock-paper-scissors for final decision.",
    "Runs a marathon but stops halfway for chai break.",
    "Wins toss and chooses to go home early.",
    "Appeals for LBW in a football match.",
    "Tries DRS in a street gully cricket game.",
    "Hits six and asks for GST refund on the ball.",
    "Practices yoga during timeout and forgets the score.",
    "Buys expensive sports shoes but only walks to the fridge.",
    "Breaks world record in warm-up session only.",
    "Argues with umpire using Google search results."
]
international = [
    "Declares war on Monday but cancels due to weekend plans.",
    "Travels abroad and forgets which country he is in.",
    "Attends UN meeting thinking it was a wedding function.",
    "Tries to pay in rupees at international airport.",
    "Applies for visa to visit his own house.",
    "Gives speech in English but subtitles appear in confusion.",
    "Starts international summit over best pani puri flavor.",
    "Asks customs if they accept UPI internationally.",
    "Misses flight and blames different time zone.",
    "Launches global peace talk but forgets the agenda.",
    "Waves at foreign media thinking it's a family wedding.",
    "Creates diplomatic issue over missing hotel WiFi password."
]
entertainment = [
    "Auditions for a movie but forgets the dialogue and sings a bhajan instead.",
    "Starts a YouTube channel and subscribes to himself for support.",
    "Wins an award but thanks the wrong parents.",
    "Cries during horror movie and asks ghost for autograph.",
    "Releases a song but only his alarm tone plays it.",
    "Forgets lyrics during live show and blames network issue.",
    "Declares himself superstar after 17 Instagram likes.",
    "Starts web series but season ends before episode 1.",
    "Buys expensive mic but records voice in bathroom echo.",
    "Creates dance reel and slips before the beat drops."
]
education = [
    "Studies whole syllabus but exam comes from 'out of syllabus'.",
    "Writes name correctly and considers paper successful.",
    "Opens book for motivation and falls asleep instantly.",
    "Asks teacher for hint and gets life lesson instead.",
    "Brings calculator to English exam confidently.",
    "Prepares for wrong subject and still feels proud.",
    "Submits blank paper and calls it minimalist answer sheet.",
    "Studies 5 minutes and takes 2 hour break.",
    "Forms group study but only orders snacks.",
    "Promises to start studying from tomorrow since 2019."
]
funny = ["Drinks shampoo by mistake and still complains about the flavor.",
    "Eats a bug and rates it 3 out of 10 for texture.",
    "Goes to Israel and forgets the passport at home.",
    "Buys 47 bananas and opens a fruit startup the next day.",
    "Runs from a pigeon and loses the race.",
    "Laughs at the ceiling fan and waits for it to laugh back.",
    "Orders pizza for the neighbor's dog and tips generously.",
    "Hides inside a cupboard and declares it a luxury apartment.",
    "Tries to charge the TV remote and blames the electricity board.",
    "Writes a love letter to WiFi and gets ignored again.",
    "Goes to Antarctica wearing flip-flops and asks for sunscreen.",
    "Argues with Google Maps and still takes the wrong turn."
]
business = [
    "Launches startup with zero idea but full confidence.",
    "Pitches to investors using meme presentation.",
    "Prints CEO on visiting card before business starts.",
    "Declares company unicorn after first ₹100 profit.",
    "Starts meeting but forgets why it was scheduled.",
    "Opens office just for WiFi and AC.",
    "Creates business plan copied from motivational quotes.",
    "Sells air in bottles as 'premium oxygen'.",
    "Raises funding from relatives only.",
    "Writes 'future billionaire' in bio before revenue."
]

# def headlines():
#     while True:
#         Name = random.choice(names)
#         v = [business,tech,sports,funny,education,entertainment,international]
#         choice = random.choice(random.choice(v))
#         print(f"BREAKING NEWS! {Name} {choice}")
        
#         ask = input("Do Want to Create Another Fake News? [Yes/No] :")
#         if ask.lower() =="no":
#             break


categories = {
    "Business": business,
    "Tech": tech,
    "Sports": sports,
    "Funny": funny,
    "Education": education,
    "Entertainment": entertainment,
    "International": international
}



def headlines():
    while True:
        Names = random.choice(names)
        category = random.choice(list(categories.keys()))
        news = random.choice(categories[category])
        print(f"\n  BREAKING NEWS [{category}]")
        print(f"{Names} {news}")

        ask = input("\nDo You Want to make more Fake News ? [y/n] :")
        if ask.lower() in ["n","no"]:
            break


headlines()



