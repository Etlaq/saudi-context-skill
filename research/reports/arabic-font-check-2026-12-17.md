# Which face drew the text?

17 December 2026 · [Scenario S7](../../docs/agent-scenarios.md) · [Typography guide](../../skills/saudi-context/references/localization/arabic-typography.md#loading-and-subsetting) · [Exact font files](../../skills/saudi-context/references/citations/localization/arabic-typography.md#font-file-check-on-17-december-2026)

Chromium downloaded IBM Plex Sans Arabic Regular’s Latin Extended file for `Ł Ā`.
The two letters shared a CSS family and a declared range. Plex drew `Ł`, but the local
Noto Sans drew `Ā`. The font’s character map omitted U+0100. The CSS range included it.
A designer checking only the Arabic heading or the Network panel would miss this fallback.

The [separate riyal check](../../skills/saudi-context/references/citations/localization/arabic-typography.md#font-file-check-on-17-december-2026)
inspected the character maps in the same nine files for U+20C1. The price component uses
the approved SVG. The browser cases below isolate the text faces.

## Results

We inspected six text nodes per load. All three families drew `شُحْنَتُكَ،`, `٣`, `AZ` and `12`
with their intended Regular faces. Marks were visible on the baseline screenshots at 30 CSS px.
The Latin Extended test exposed the difference.

| Weight 400 family | Ł U+0141 | Ā U+0100 | With Arabic blocked | With Latin blocked | With Latin Extended blocked |
|---|---|---|---|---|---|
| IBM Plex Sans Arabic | Plex | Noto Sans | Vazirmatn for Arabic | Noto Sans for AZ and 12 | Noto Sans for both letters |
| Cairo | Cairo | Cairo | Vazirmatn for Arabic | Noto Sans for AZ and 12 | Noto Sans for both letters |
| Noto Sans Arabic | Noto Sans Arabic | Noto Sans Arabic | Vazirmatn for Arabic | Noto Sans for AZ and 12 | Noto Sans for both letters |

All 12 browser cases matched these expectations. We downloaded the stylesheets and nine files a
second time, compared their bytes and repeated the cases. Results matched. Local fallback
faces vary by platform. These results cover only the named characters, builds and Regular weight
in Chromium 160.0.8195.19 on Linux. The browser fixture used a 390px viewport and `ar-SA`.
It did not test smaller UI sizes, all combining sequences or real devices.

For an S7 handoff, link the [exact licence](https://raw.githubusercontent.com/IBM/plex/master/LICENSE.txt),
supply the CSS and say which Arabic and Latin runs you checked. In a product, include the names,
accents, marks and digits that readers will actually encounter. When a required letter falls
back, test a companion face or another build and check the shared baseline again. Preserve
the spelling of the name.

## Repeat the check

For a quick manual test, put the six samples in separate spans. In Chrome inspect each span under
[Computed → Rendered Fonts](https://developer.chrome.com/docs/devtools/rendering/apply-effects).
Compare with the font requests. Block each subset’s URL separately, reload and check which runs
change. The [range descriptor](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/unicode-range)
determines which characters can trigger a request.

For the automated test use a scratch directory with Python 3, curl, Node.js and Playwright for
Node (tested with 1.66.0 and its bundled Chromium). Save the first block as `get.py` and run
`python3 get.py`. It downloads CSS for the recorded user agent and the three relevant subsets
per family. Check the hashes below before interpreting a changed result.

```python
import pathlib, re, subprocess
ua = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
for name in ('IBM Plex Sans Arabic', 'Cairo', 'Noto Sans Arabic'):
    key = name.replace(' ', '')
    src = 'https://fonts.googleapis.com/css2?family=' + name.replace(' ', '+') + ':wght@400&display=swap'
    def fetch(url, dest):
        subprocess.run(['curl', '-fsSL', '--max-time', '20', '-A', ua, url, '-o', dest], check=True)
    fetch(src, key + '.css')
    css = pathlib.Path(key + '.css').read_text()
    for subset in ('arabic', 'latin', 'latin-ext'):
        block = css.split('/* ' + subset + ' */')[1].split('}')[0]
        url = re.search(r'url\((https://fonts\.gstatic\.com/[^)]+\.woff2)\)', block)[1]
        fetch(url, key + subset + '.woff2')
```

Save this block as `subset-check.cjs` beside the files and run `node subset-check.cjs`. It
intercepts requests using the local copies and reports the PostScript name drawn for each
sample in the order shown in `words`. A failed assertion means the rendered result differs
from this snapshot. Inspect the reported node before deciding whether the new result is better.

```js
const {chromium} = require("playwright");
const fs = require("node:fs");
const assert = require("node:assert/strict");
const words = {ar:"شُحْنَتُكَ،", hind:"٣", latin:"AZ", digits:"12", ext:"Ł", macro:"Ā"};
(async () => {
 const browser = await chromium.launch();
 try {
  console.log("Chromium", browser.version());
  for (const font of ["IBM Plex Sans Arabic", "Cairo", "Noto Sans Arabic"]) {
   const base = font.replaceAll(" ", "");
   const urls = new Map();
   const css = fs.readFileSync(base+".css","utf8")
      .replace(/\/\* ([\w-]+) \*\/(\s*@font-face[^}]*url\()([^)]+)/g,
       (_, subset, prefix, url) => {
         urls.set(url,subset);
         return prefix+url;
       });
   for (const block of ["none","arabic","latin","latin-ext"]) {
    const page = await browser.newPage({locale:"ar-SA",viewport:{width:390,height:450}});
    const cdp = await page.context().newCDPSession(page);
    await cdp.send("DOM.enable");
    await cdp.send("CSS.enable");
    const seen = new Set();
    await page.route("**/*", route => {
      const subset = urls.get(route.request().url());
      if (!subset || subset === block) return route.abort();
      seen.add(subset);
      return route.fulfill({path:base+subset+".woff2",contentType:"font/woff2",
        headers:{"access-control-allow-origin":"*"}});
    });
    const runs = Object.entries(words).map(([id,text]) =>
      '<bdi id="'+id+'">'+text+'</bdi>').join(" ");
    await page.setContent('<html lang=ar-SA dir=rtl><style>'+css+
      'body{font:30px/1.8 "'+font+'",system-ui,sans-serif;font-synthesis:none;letter-spacing:0}</style>'+runs+'</html>');
    await page.evaluate(async()=>{await document.fonts.ready});
    const {root} = await cdp.send("DOM.getDocument");
    const results = {};
    for (const id of Object.keys(words)) {
      const {nodeId} = await cdp.send("DOM.querySelector",{nodeId:root.nodeId,selector:"#"+id});
      const {fonts} = await cdp.send("CSS.getPlatformFontsForNode",{nodeId});
      assert(fonts.length);
      results[id] = fonts.map(f=>f.postScriptName).join(",");
      const subset = {ar:"arabic",hind:"arabic",latin:"latin",digits:"latin",ext:"latin-ext",macro:"latin-ext"}[id];
      const shouldLoad = subset !== block && !(id==="macro" && base==="IBMPlexSansArabic");
      assert.equal(fonts.every(f=>f.isCustomFont && f.familyName===font),shouldLoad,JSON.stringify({id,block,font,fonts}));
    }
    console.log(font, block, Array.from(seen).join(" "), Object.values(results).join(" "));
    if (block==="none") await page.screenshot({path:base+"-subset-test.png"});
    await page.close();
   }
  }
 } finally { await browser.close(); }
})();

```

## Snapshot hashes

Compare with `sha256sum *.woff2` in the scratch directory. Use
`fc-query --format='%{charset}' IBMPlexSansArabiclatin-ext.woff2` to check the
Plex character map. Look for hexadecimal `141` and the absence of `100`, including inside ranges.

```text
1b36945f5f6a3d1fed3783999b887d0c56cfd66a41a04212a28aa79abbdff0e1  Cairoarabic.woff2
85cb4cd0cf1c316837d152384ccced0a2449bb4333bf0c29f6db0649c141cb9a  Cairolatin-ext.woff2
1e12ba8a71e04bed2e7d75c3bb3f147b8650888a6a4ccd56c12931601ec3afe6  Cairolatin.woff2
6010e7fd0dce5d527583951750728cbe3c895efbd16aa0f809ab8c824878c9d8  IBMPlexSansArabicarabic.woff2
1935fa1a3326fcd48e20abe864bb30ace43fe58bd572f354c24271ea66208e04  IBMPlexSansArabiclatin-ext.woff2
9ed8dcb02e6c7246de4c120295fafa39a7bb73085f4951a4524a07dc911069f2  IBMPlexSansArabiclatin.woff2
4e2ca0745c908761dc5c5db951662873887c59366fa1a5693ad22c0864abf1bd  NotoSansArabicarabic.woff2
6957180cd07de446ce5828b65cf949e9e4ad8b05456332331b63af2088d8f110  NotoSansArabiclatin-ext.woff2
290bdad021425e6ba6263c27d38652403f9b1a9ee74f5bbd2c62905b13f71b8c  NotoSansArabiclatin.woff2
```
