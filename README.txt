ਬਾਬਾ ਵਿਸ਼ਵਕਰਮਾ ਜੀ — ਵੱਖਰੀ Android PWA ਐਪ

ਇਹ ਐਪ ਤੁਹਾਡੀ ਪੁਰਾਣੀ Punjabi Samaan Record ਐਪ ਤੋਂ ਵੱਖਰੀ ਹੈ। ਪੁਰਾਣੀ ਐਪ ਦੇ repository ਵਿੱਚ ਇਹ ਫਾਈਲਾਂ ਨਾ ਪਾਓ।

ਫੀਚਰ:
- ਐਡਮਿਨ 1 / ਐਡਮਿਨ 2 ਚੋਣ
- ਭਾਂਡੇ ਬਟਨ ਪੁਰਾਣੀ ਐਪ ਖੋਲ੍ਹਦਾ ਹੈ
- ਪਾਠ ਦਾ ਹਿਸਾਬ, 100 ਕਤਾਰਾਂ ਅਤੇ ਆਪਣੇ ਆਪ ਕੁੱਲ ਰਕਮ
- CSV/JSON ਡਾਊਨਲੋਡ, ਸ਼ੇਅਰ, ਪ੍ਰਿੰਟ/PDF ਅਤੇ ਬੈਕਅੱਪ/ਰੀਸਟੋਰ
- QR ਕੋਡ ਫੋਨ 'ਤੇ ਹੀ ਬਣਦਾ ਹੈ; QR ਬਣਾਉਣ ਲਈ Admin ਨੂੰ Internet ਦੀ ਲੋੜ ਨਹੀਂ
- QR ਵਿੱਚ ਪਾਠ ਦੀ ਲਿਸਟ URL ਦੇ ਅੰਦਰ ਹੁੰਦੀ ਹੈ। ਗਾਹਕ ਨੂੰ GitHub Pages ਵਾਲੀ ਐਪ ਖੋਲ੍ਹਣ ਲਈ Internet ਚਾਹੀਦਾ ਹੈ। ਗਾਹਕ ਨੂੰ Admin ਦਾ ਫੋਨ ਨੰਬਰ ਨਹੀਂ ਦਿਖਾਇਆ ਜਾਂਦਾ।
- QR ਦੀ ਡਾਟਾ ਸਮਰੱਥਾ ਸੀਮਿਤ ਹੈ; ਬਹੁਤ ਵੱਡੀ ਲਿਸਟ ਹੋਣ 'ਤੇ QR ਬਣਾਉਣ ਦੀ ਬਜਾਏ PDF/ਸ਼ੇਅਰ ਵਰਤੋ।

GitHub Pages ਉੱਤੇ ਚਲਾਉਣ ਲਈ:
1. ZIP Extract ਕਰੋ।
2. ਨਵਾਂ repository ਬਣਾਓ: baba-vishwakarma-ji
3. ਪੰਜੇ ਫਾਈਲਾਂ (index.html, manifest.webmanifest, sw.js, icon.svg, qrcode-core.js, README.txt) root ਵਿੱਚ upload ਕਰੋ।
4. Settings > Pages > Deploy from branch > main > /(root) ਚੁਣੋ।
5. Pages site ਪਹਿਲੀ ਵਾਰ online ਖੋਲ੍ਹੋ। Android Chrome menu > Add to Home screen / Install app.

QR customer view:
- Admin QR ٺاهે ત્યારે current saved record URL fragment માં encoded થાય છે.
- Customer scans the QR, opens the GitHub Pages app, and sees a read-only list with CSV download and Print/Save as PDF.
- No customer contact number is included in the shared record.

ਨੋਟ: ਦੋਵੇਂ Admin ਫੋਨਾਂ ਦੇ ਰਿਕਾਰਡ ਵੱਖਰੇ local storage ਵਿੱਚ ਰਹਿੰਦੇ ਹਨ। ਇਹ QR ਸਿਰਫ਼ ਮੌਜੂਦਾ ਹਿਸਾਬ ਸਾਂਝਾ ਕਰਦਾ ਹੈ; live sync ਨਹੀਂ ਕਰਦਾ।
