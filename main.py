import argparse, os, sys, qrcode
from datetime import datetime
from colorama import init, Fore

init(autoreset=True)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", default=os.getenv("QR_URL", "https://www.njit.edu"), help="URL to encode")
    p.add_argument("--outdir", default="./qr_codes", help="Output directory")
    args = p.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(args.outdir, f"qr_{ts}.png")
    qrcode.make(args.url).save(filename)
    print(Fore.GREEN + f"Generated QR for {args.url}")
    print(Fore.CYAN + f"Saved to {filename}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
