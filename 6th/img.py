from pypdf import PdfReader
from pypdf.generic import IndirectObject
import re

PDF_FILE = "a3bA0A82d8.pdf"   # change this

def resolve(obj, reader):
    if isinstance(obj, IndirectObject):
        return obj.get_object()
    return obj

def extract_js_from_names(reader):
    print("\n[+] Checking /Names → /JavaScript ...")
    try:
        names = reader.trailer["/Root"]["/Names"]["/JavaScript"]["/Names"]
        for i in range(0, len(names), 2):
            name = names[i]
            js_obj = resolve(names[i+1], reader)
            print(f"\n[!] JavaScript Name: {name}")
            print("-" * 60)
            print(js_obj["/JS"])
            print("-" * 60)
    except Exception:
        print("[-] No JavaScript in /Names")

def extract_openaction_js(reader):
    print("\n[+] Checking /OpenAction ...")
    try:
        action = reader.trailer["/Root"]["/OpenAction"]
        action = resolve(action, reader)
        if "/JS" in action:
            print("[!] OpenAction JavaScript found")
            print("-" * 60)
            print(action["/JS"])
            print("-" * 60)
    except Exception:
        print("[-] No OpenAction JavaScript")

def extract_page_js(reader):
    print("\n[+] Checking page-level JavaScript ...")
    found = False
    for i, page in enumerate(reader.pages):
        try:
            annots = page.get("/Annots")
            if annots:
                for a in annots:
                    annot = resolve(a, reader)
                    if annot.get("/A") and annot["/A"].get("/JS"):
                        print(f"[!] Page {i} JavaScript found")
                        print("-" * 60)
                        print(annot["/A"]["/JS"])
                        print("-" * 60)
                        found = True
        except Exception:
            pass
    if not found:
        print("[-] No page-level JavaScript")

def extract_streams(reader):
    print("\n[+] Extracting all object streams (preview)...")
    seen = set()

    def walk(obj):
        obj = resolve(obj, reader)
        if id(obj) in seen:
            return
        seen.add(id(obj))

        if hasattr(obj, "get_data"):
            data = obj.get_data()
            text = data.decode("latin-1", errors="ignore")
            print("\n[+] Stream detected")
            print("-" * 60)
            print(text[:800])
            print("-" * 60)

            if re.search(r"[A-Za-z0-9+/]{40,}={0,2}", text):
                print("[!] Possible Base64 content detected")

        if isinstance(obj, dict):
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for v in obj:
                walk(v)

    walk(reader.trailer)

def main():
    print("[*] Loading PDF...")
    reader = PdfReader(PDF_FILE)

    print(f"[+] Pages: {len(reader.pages)}")

    extract_js_from_names(reader)
    extract_openaction_js(reader)
    extract_page_js(reader)
    extract_streams(reader)

    print("\n[✓] Analysis complete")

if __name__ == "__main__":
    main()
