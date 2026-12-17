"""ANiMExANiME Universe TECH - Password Strength Checker. Offline, never stores or sends passwords. TSGG community."""
import getpass, math, re
COMMON={"password","123456","qwerty","letmein","admin","anime","12345678"}
def check(pw):
    tips=[]; pool=0
    if re.search(r"[a-z]",pw): pool+=26
    if re.search(r"[A-Z]",pw): pool+=26
    if re.search(r"[0-9]",pw): pool+=10
    if re.search(r"[^A-Za-z0-9]",pw): pool+=32
    entropy=round(len(pw)*math.log2(pool),1) if pool else 0
    if len(pw)<12: tips.append("Use at least 12 characters")
    if pw.lower() in COMMON: tips.append("Avoid common passwords")
    if re.search(r"(.)\1\1",pw): tips.append("Avoid repeated characters")
    if not re.search(r"[^A-Za-z0-9]",pw): tips.append("Add symbols")
    label="strong" if entropy>=70 else "medium" if entropy>=45 else "weak"
    return {"strength":label,"entropy_bits":entropy,"tips":tips}
if __name__=="__main__":
    print(check(getpass.getpass("Password (hidden): ")))
