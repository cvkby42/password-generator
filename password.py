import argparse, random, string

def generate(length=12, digits=True, symbols=True):
    pool = string.ascii_letters
    if digits: pool += string.digits
    if symbols: pool += "!@#$%^&*()-_=+[]{};:,.?"
    rnd = random.SystemRandom()
    return ''.join(rnd.choice(pool) for _ in range(length))

def main():
    ap = argparse.ArgumentParser(description="Password generator")
    ap.add_argument("-l","--length", type=int, default=12)
    ap.add_argument("--no-digits", action="store_true")
    ap.add_argument("--no-symbols", action="store_true")
    args = ap.parse_args()
    print(generate(args.length, not args.no_digits, not args.no_symbols))

if __name__ == "__main__":
    main()
