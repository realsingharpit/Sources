import json, os, time, urllib.parse, urllib.request, html
PAGES = {
 "short-vcr-kal-ki-ghatna": ("VCR Ne Kal Ki Ghatna Dikhayi", ["Indian folklore","urban legend","1990s India television","videocassette recorder","VHS","Doordarshan"], ""),
 "short-aaina-kursi": ("Aaine Mein Woh Kamra Jo Tha Hi Nahi", ["Indian folklore","haveli India history","mirror folklore legend","haunted house India","urban legend"], ""),
 "short-neem-phaatak-bus": ("1996 Ki Aakhri Bus Aur Neem Phaatak Ki Ticket", ["Indian folklore","bus transport India history","urban legend","1990s India","neem tree India"], ""),
 "long-ghada-awaazein": ("Ghade Mein Band Sheher Ki Awaazein", ["Indian folklore","river folklore India","pottery India history","monsoon India culture","fisherman India","clay pot India"], "https://youtu.be/-Ebp1_NDPGE"),
 "short-dada-sandook-lifafa": ("Dada Ke Sandook Mein Jang Lagi Chaabi", ["Indian folklore family","New Year India traditions","heirloom India family history","old letters India history","keys locks history India","grandfather stories India folklore","envelope postal history India","New Year resolutions history"], "https://youtube.com/shorts/77QrT4GIhNE"),
 "short-ruki-ghadi": ("Ruki Hui Ghadi Bara Baje Phir Chali", ["wall clock history","time folklore India","New Year midnight traditions","clock repair history","Indian family traditions festival","midnight New Year celebration India","grief remembrance traditions India","analog clock history"], "https://youtube.com/shorts/TCUHnC5lzms"),
 "short-platform-tasveer": ("Platform Par Purani Tasveer Kyun Jalayi", ["railway station India history","Indian Railways nostalgia","New Year India travel","photograph history India","railway platform India culture","train journey India folklore","letting go past psychology","New Year morning traditions India"], "https://youtube.com/shorts/0ssr1GX8MBo"),
 "long-naye-saal-telephone-booth": ("Band STD Booth Ka Phone Khud Baj Utha", ["STD booth India history","telephone booth India","public telephone history","1999 New Year Eve","millennium celebrations India","telecommunications India 1990s","landline telephone India history","telephone folklore urban legend","time travel stories India","father son relationship India film","railway station India night","New Year Eve 1999 celebrations","Y2K India","telephone exchange India history","PCO booth India","trunk call India history","coin telephone history","Indian Railways 1999","family reconciliation stories","midnight telephone call folklore"], "https://youtu.be/zJSgQe3or7M"),
 
}
def fetch(q):
    url = "https://en.wikipedia.org/w/api.php?action=query&format=json&formatversion=2&list=search&srlimit=50&srsearch=" + urllib.parse.quote(q)
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"RealArpitSinghSources/1.0 (https://realsingharpit.github.io/)"})
            data = json.load(urllib.request.urlopen(req, timeout=30))
            if "query" in data:
                return data["query"].get("search", [])
            print("retry", q, data.get("error", {}))
        except Exception as e:
            print("retry", q, e)
        time.sleep(5 + attempt * 5)
    return []
for folder, (title, queries, video) in PAGES.items():
    seen = {}
    for q in queries:
        for item in fetch(q):
            t = item["title"]
            seen[t] = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))
        time.sleep(1)
    items = "".join('<li><a href="%s">%s</a></li>' % (html.escape(u), html.escape(t)) for t, u in seen.items())
    video_link = ('<p><a href="%s">%s</a></p>' % (html.escape(video), html.escape(video))) if video else ""
    page = '<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s - Sources</title><style>body{font-family:system-ui,sans-serif;max-width:900px;margin:40px auto;padding:0 20px;line-height:1.7;background:#0b1020;color:#f5f5f5}a{color:#ffd166}li{margin:6px 0}</style></head><body><nav><a href="https://www.youtube.com/@RealArpitSingh">https://www.youtube.com/@RealArpitSingh</a> | <a href="https://www.instagram.com/real.arpitsingh/">https://www.instagram.com/real.arpitsingh/</a></nav><h1>%s</h1>%s<ul>%s</ul></body></html>' % (html.escape(title), html.escape(title), video_link, items)
    os.makedirs(folder, exist_ok=True)

  _extra=["fairground India history","carousel history","wooden horse fair","New Year India traditions","Indian folklore family","1990s India nostalgia","village fair India","fireworks New Year","childhood memories India","father daughter story","merry go round history","folk toys India","fairground rides history","Indian festivals winter","nostalgia psychology","intergenerational memory"]
  _seen={}
  for _q in _extra:
   for _item in fetch(_q):
    _t=_item["title"]
    _seen[_t]="https://en.wikipedia.org/wiki/"+urllib.parse.quote(_t.replace(" ","_"))
   time.sleep(1)
  _items="".join('<li><a href="%s">%s</a></li>'%(html.escape(u),html.escape(t)) for t,u in _seen.items())
  _video="https://youtu.be/PgkloLbQjdE"
  _page='<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Mele Ka Lakdi Ka Ghoda - Sources</title><style>body{font-family:system-ui,sans-serif;max-width:900px;margin:40px auto;padding:0 20px;line-height:1.7;background:#0b1020;color:#f5f5f5}a{color:#ffd166}li{margin:6px 0}</style></head><body><nav><a href="https://www.youtube.com/@RealArpitSingh">https://www.youtube.com/@RealArpitSingh</a> | <a href="https://www.instagram.com/real.arpitsingh/">https://www.instagram.com/real.arpitsingh/</a></nav><h1>Mele Ka Lakdi Ka Ghoda</h1><p><a href="'+_video+'">'+_video+'</a></p><ul>'+_items+'</ul></body></html>'
  os.makedirs("long-mele-ka-lakdi-ghoda",exist_ok=True)
  open("long-mele-ka-lakdi-ghoda/index.html","w",encoding="utf-8").write(_page)
print("long-mele-ka-lakdi-ghoda",len(_seen))
   open(os.path.join(folder, "index.html"), "w", encoding="utf-8").write(page)
   print(folder, len(seen))
