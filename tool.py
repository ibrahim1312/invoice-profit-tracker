import argparse, csv, json
from collections import defaultdict
from datetime import date
from decimal import Decimal

def report(path):
    totals=defaultdict(lambda:[Decimal(0),Decimal(0)])
    with open(path,encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            month=date.fromisoformat(r["date"]).isoformat()[:7]
            amount=Decimal(r["amount"])
            kind=r["type"]
            if kind not in ("income","expense") or not amount.is_finite() or amount<0:
                raise ValueError("Invalid transaction")
            totals[month][kind=="expense"]+=amount
    return {m:{"income":str(i),"expenses":str(e),"profit":str(i-e)} for m,(i,e) in sorted(totals.items())}

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("csv"); a=p.parse_args()
    print(json.dumps(report(a.csv),indent=2))
