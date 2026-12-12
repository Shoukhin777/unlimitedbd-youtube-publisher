# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run,live
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--upload");a=p.parse_args()
    try:
        d=json.loads(Path(a.input).read_text(encoding="utf-8"));print(json.dumps(live(d,a.upload) if a.upload else run(d),indent=2))
    except Exception:p.error("request failed or upload result uncertain; verify channel before retry")
if __name__=="__main__":main()
