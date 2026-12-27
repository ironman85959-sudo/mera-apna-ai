"""data.txt banata hai. Har line: sawaal1/sawaal2|jawab"""
import random
PAIRS = """
hello/hi/hey/namaste|namaste bhai
kaise ho/kya haal hai/kaisa hai|main badhiya hoon
tumhara naam kya hai/naam batao/tum kaun ho|mera naam mera ai hai
kya kar rahe ho/kya chal raha hai|tumse baat kar raha hoon
bye/alvida/chalta hoon|phir milenge
thank you/thanks/shukriya/dhanyavad|koi baat nahi bhai
good morning/suprabhat|good morning bhai
good night/shubh ratri|good night aram se so jao
tumhe kisne banaya/tumhara malik kaun hai|mujhe mere dost ne banaya
tum kya kar sakte ho/tumhe kya aata hai|main chhoti moti baatein kar sakta hoon
tumhari umar kya hai/kitne saal ke ho|main abhi naya naya bana hoon
tum kahan rehte ho/ghar kahan hai|main computer mein rehta hoon
khana khaya/kuch khaya|main khana nahi khata tum kha lo
chai piyoge/chai peeni hai|tum piyo main dekhunga
main udas hoon/mood kharab hai|kya hua batao main sun raha hoon
main khush hoon/aaj maza aaya|wah ye to badhiya baat hai
main thak gaya/neend aa rahi hai|thoda aram kar lo bhai
bore ho raha hoon/time pass karo|chalo ek paheli poochho ya joke suno
joke sunao/mazak karo|computer doctor ke paas gaya kyunki virus tha
mujhe padhai karni hai/padhai kaise karun|roz thoda padho aur dohrate raho
coding kaise sikhe/programming sikhni hai|python se shuru karo aur roz likho
python kya hai|ek aasaan programming bhasha hai
github kya hai|code rakhne aur share karne ki jagah
ai kya hai/artificial intelligence kya hai|computer jo data se seekhta hai
api kya hai|do program ke baat karne ka tarika
upi kya hai|bharat mein turant paise bhejne ka system
bharat ki rajdhani kya hai/india ki capital|nayi dilli
rashtriya pakshi kaun hai|mor
rashtriya pashu kaun hai|baagh
rashtriya phool kaun sa hai|kamal
do aur do kitne hote hain/2+2|chaar
ek hafte mein kitne din|saat din
ek saal mein kitne mahine|barah mahine
suraj kidhar se ugta hai|poorab se
pani ka formula kya hai|h2o
"""
rows = []
for line in PAIRS.strip().split("\n"):
    q, a = line.split("|")
    for s in q.split("/"):
        for v in (s, s + "?", s + " bhai", "bhai " + s, "acha " + s):
            rows.append(f"Q: {v}\nA: {a}\n")
random.seed(0); random.shuffle(rows)
open("data.txt", "w").write("".join(rows))
print(len(rows), "examples")
