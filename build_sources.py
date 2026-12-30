import json, os, time, urllib.parse, urllib.request, html
PAGES = {
 "short-vcr-kal-ki-ghatna": ("VCR Ne Kal Ki Ghatna Dikhayi", ["Indian folklore","urban legend","1990s India television","videocassette recorder","VHS","Doordarshan","Indian mythology folklore","haunted places India"]),
 "short-aaina-kursi": ("Aaine Mein Woh Kamra Jo Tha Hi Nahi", ["Indian folklore","haveli India history","mirror folklore legend","haunted house India","urban legend","1990s India","Indian ghost folklore","old mansion India heritage"]),
 "short-neem-phaatak-bus": ("1996 Ki Aakhri Bus Aur Neem Phaatak Ki Ticket", ["Indian folklore","bus transport India history","urban legend","1990s India","neem tree India folklore","Indian ghost folklore","public transport India","doppelganger folklore"]),
 "long-ghada-awaazein": ("Ghade Mein Band Sheher Ki Awaazein", ["Indian folklore","river folklore India","pottery India history","monsoon India culture","fisherman India tradition","Indian mythology river","urban legend India","1990s India","Indian folk tales","sound folklore legend","clay pot archaeology India","Ganga folklore","Indian village life","oral tradition India","Indian rivers mythology","terracotta India history"]),
}
def fetch(q):
    url = "https://en.wikipedia.org/w/api.php?action=query&format=json&formatversion=2&list=search&srlimit=50&srsearch=" + urllib.parse.quote(q)
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "RealArpitSinghSources/1.0 (https://realsingharpit.github.io/)"})
            data = json.load(urllib.request.urlopen(req, timeout=30))
            if "query" in data:
                return data["query"].get("search", [])
            print("retry", q, data.get("error", {}))
        except Exception as e:
            print("retry", q, e)
        time.sleep(5 + attempt * 5)
    return []
for folder, (title, queries) in PAGES.items():
    seen = {}
    for q in queries:
        for item in fetch(q):
            t = item["title"]
            seen[t] = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))
        time.sleep(2)
    items = "".join("<li><a href=\"%s\">%s</a></li>" % (html.escape(u), html.escape(t)) for t, u in seen.items())
    page = "<!doctype html><html lang=\"hi\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>" + html.escape(title) + " - Sources</title><style>body{font-family:system-ui,sans-serif;max-width:820px;margin:40px auto;padding:0 20px;line-height:1.7;background:#0b1020;color:#eef2ff}a{color:#8ecbff}li{margin:6px 0}</style></head><body><h1>" + html.escape(title) + " - Sources</h1><p><a href=\"https://www.youtube.com/@RealArpitSingh\">YouTube @RealArpitSingh</a> - <a href=\"https://www.instagram.com/real.arpitsingh/\">Instagram @real.arpitsingh</a></p><p id=\"video\"></p><ol>" + items + "</ol></body></html>"
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, "index.html"), "w", encoding="utf-8").write(page)
    print(folder, len(seen))
