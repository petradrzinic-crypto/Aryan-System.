import os, time, requests

# Colors
G, R, W, Y, C = '\033[1;32m', '\033[1;31m', '\033[1;37m', '\033[1;33m', '\033[1;36m'

# --- TERE REAL LINKS AUR NUMBERS ---
WP_LINKS = ["https://wa.me/48459069245", "https://wa.me/48459268065"]
INSTA_LINK = "https://www.instagram.com/fzplu_gs?igsh=MWQxZTVjanozMm9vag=="
YT_LINK = "https://youtube.com/@aryanmalik-0786?si=S9odpz8egj0scV2u"
NUM_API_KEY = "2f90ac457e92aac87de61b7366a54d35" # Numverify API Key

def hacker_voice():
    os.system("termux-tts-speak 'Hey dear, welcome. This tool is made by Aryan.'")

def banner():
    os.system('clear')
    print(f"""{G}
    █████  ██████  ██    ██  █████  ███    ██ 
    ██   ██ ██   ██  ██  ██  ██   ██ ████   ██ 
    ███████ ██████    ████   ███████ ██ ██  ██ 
    ██   ██ ██   ██    ██    ██   ██ ██  ██ ██ 
    ██   ██ ██   ██    ██    ██   ██ ██   ████ 
    
    {C}      [ THE UNDERGROUND OSINT SYSTEM V12.0 ]
    {R}==================================================
    {W}  [+] OWNER    :  ARYAN DASH (The Ghost)
    {W}  [+] CONTACT  :  {G}WP: +48 459069245
    {R}==================================================
    """)

def number_scanner():
    banner()
    print(f"{Y}--- [ REAL NUMBER SCANNER (OSINT) ] ---")
    number = input(f"{W}\n[?] Target Number (With Country Code, e.g., 91...): {G}")
    
    print(f"\n{Y}[*] Connecting to Satellite Database...")
    time.sleep(1)
    
    try:
        url = f"http://apilayer.net/api/validate?access_key={NUM_API_KEY}&number={number}"
        res = requests.get(url).json()
        
        if res.get("valid"):
            print(f"\n{G}>>> [ SCAN RESULTS FOUND ] <<<")
            print(f"{W}Number     : {Y}{res['number']}")
            print(f"{W}Country    : {Y}{res['country_name']} ({res['country_code']})")
            print(f"{W}Location   : {Y}{res['location']}")
            print(f"{W}Carrier    : {Y}{res['carrier']}")
            print(f"{W}Line Type  : {Y}{res['line_type']}")
            
            # Smart Links
            print(f"\n{C}[+] Quick Links Generated:")
            print(f"{G}WhatsApp  : {W}https://wa.me/{number}")
        else:
            print(f"\n{R}[!] Invalid Number or API Limit Reached.")
            
    except Exception as e:
        print(f"\n{R}[!] Error: System Offline.")
    
    input(f"\n{W}Press Enter to go back...")
    main_menu()

def verify_and_unlock():
    os.system('clear')
    print(f"{R}==================================================")
    print(f"{W}      [!] SYSTEM LOCK: VERIFICATION REQUIRED [!]")
    print(f"{R}==================================================")
    print(f"{Y}\nTool unlock karne ke liye tasks poore karein:{W}")
    
    input(f"\n{G}[1] {W}Subscribe YouTube (Enter)")
    os.system(f"termux-open-url {YT_LINK}")
    input(f"{G}[2] {W}Follow on Instagram (Enter)")
    os.system(f"termux-open-url {INSTA_LINK}")

    print(f"\n{Y}[*] Checking Status... Accessing ARYAN-SYSTEM.")
    time.sleep(2)
    hacker_voice()
    main_menu()

def main_menu():
    banner()
    print(f"{G}[1] {W}Number Scanner (Real OSINT)")
    print(f"{G}[2] {W}Mass Report (Ban Attack)")
    print(f"{G}[3] {W}SMM Panel (Followers Sell)")
    print(f"{G}[4] {W}International Number Shop")
    print(f"{G}[5] {W}Insta Spy (Victim Info)")
    print(f"{G}[6] {W}Fake 1M Followers Prank")
    print(f"{G}[7] {W}Owner Social Links")
    print(f"{R}[0] {W}Exit System")
    
    ch = input(f"\n{G}ARYAN-SYSTEM~# {W}")
    if ch == '1': number_scanner()
    elif ch == '0': exit()
    else: main_menu()

if __name__ == "__main__":
    verify_and_unlock()


