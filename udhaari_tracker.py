import json, os
from datetime import datetime, date
try:
    import pywhatkit as kit
    WA = True
except:
    WA = False

LEDGER_FILE = os.path.expanduser("~/ledger.json")

def load_ledger():
    if not os.path.exists(LEDGER_FILE): return []
    with open(LEDGER_FILE) as f: return json.load(f)

def save_ledger(data):
    with open(LEDGER_FILE, "w") as f: json.dump(data, f, indent=2)

def add_entry():
    print("── ADD ENTRY ──")
    name   = input("Friend ka naam: ").strip()
    phone  = input("WhatsApp number (+91...): ").strip()
    amount = float(input("Amount Rs: "))
    reason = input("Reason/Trip: ").strip()
    ledger = load_ledger()
    ledger.append({"name":name,"phone":phone,"amount":amount,"reason":reason,"date_added":str(date.today()),"paid":False})
    save_ledger(ledger)
    print(f"Done! {name} owes Rs{amount}")

def view_ledger():
    ledger = load_ledger()
    if not ledger:
        print("Ledger empty!")
        return
    total = 0
    for i,e in enumerate(ledger):
        days = (date.today()-date.fromisoformat(e["date_added"])).days
        status = "PAID" if e["paid"] else "PENDING"
        print(f"[{i}] {e['name']} | Rs{e['amount']} | {e['reason']} | {days}d | {status}")
        if not e["paid"]: total += e["amount"]
    print(f"Total: Rs{total}")

def mark_paid():
    view_ledger()
    idx = int(input("Index: "))
    l = load_ledger()
    l[idx]["paid"] = True
    save_ledger(l)
    print("Marked paid!")

def send_reminder():
    view_ledger()
    if not WA:
        print("pip install pywhatkit")
        return
    idx = int(input("Index: "))
    l = load_ledger()
    e = l[idx]
    days = (date.today()-date.fromisoformat(e["date_added"])).days
    msg = f"Hey {e['name']}! Yaad hai {e['reason']} wala Rs{e['amount']}? {days} din ho gaye. GPay kar dena!"
    now = datetime.now()
    m = now.minute+2
    h = now.hour
    if m>=60: m-=60; h+=1
    kit.sendwhatmsg(e["phone"], msg, h, m, wait_time=20, tab_close=True)
    print("Sent!")

print("UDHAARI TRACKER")
while True:
    choice = input("\n[1]Add [2]View [3]Mark Paid [4]Reminder [5]Exit\nChoice: ").strip()
    if choice == "1": add_entry()
    elif choice == "2": view_ledger()
    elif choice == "3": mark_paid()
    elif choice == "4": send_reminder()
    elif choice == "5": print("Bye!"); break
    else: print("Invalid!")
