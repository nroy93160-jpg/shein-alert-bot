import cloudscraper
import time
import re
import requests

TOKEN = "8528653643:AAF3EEG-L2Al8VB90sbZAgKFlmF-zI_KpL4"
CHAT_ID = "8522801002"
URL = "https://www.sheinindia.in/c/sverse-5939-37961"

scraper = cloudscraper.create_scraper(browser={'browser': 'chrome','platform': 'linux','desktop': True})
old_m, old_w = 0, 0
first = True

while True:
    try:
        response = scraper.get(URL, timeout=30)
        m = re.search(r'Men\s*\((\d+)\)', response.text)
        w = re.search(r'Women\s*\((\d+)\)', response.text)
        cm, cw = (int(m.group(1)) if m else 0, int(w.group(1)) if w else 0)

        if cm > 0 or cw > 0:
            if first or (cm != old_m or cw != old_w):
                diff_m = cm - old_m if not first else 0
                diff_w = cw - old_w if not first else 0
                msg = f"🚀 *Cloud Bot Live!*\n\n👨 Men: {cm} ({diff_m:+d})\n👩 Women: {cw} ({diff_w:+d})"
                requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={'chat_id': CHAT_ID, 'text': msg, 'parse_mode': 'Markdown'})
                old_m, old_w, first = cm, cw, False
    except:
        pass
    time.sleep(300)
