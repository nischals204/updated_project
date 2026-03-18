import random

ads = [
"http://free-win-prize.com",
"https://amazon.com",
"http://click-offer-now.net",
"https://google.com",
"http://bonus-offer-click.net"
]

def get_ad():
    return random.choice(ads)