# Prints the Locomotoro demo link with the public placeholder token read from kendoo.com's saved page source.
import re, sys, html
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
tok = re.search(r'linkToDemoWebsite\\":\\"[^"]*?token=([A-Za-z0-9]+)', t).group(1)
print(f"https://betman-demo.head.kendoo.pro/betman-demo/static/game.html?token={tok}&game=locomotoro&wl=demo&title=Locomotoro&lang=en&exit_url=https://kendoo.com")
