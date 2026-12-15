"""Content for the dedicated landing pages (one page per search intent).

Each page re-uses the working tool of its parent page and only changes the SEO layer: title, H1, intro, guide,
FAQ, related links and a small preset (which coin / size / tab opens first). See build_landing_pages.py."""

CRYPTO_NOTE = ("Prices are international market prices converted at the current USD to PKR rate. Exchanges and "
               "peer-to-peer sellers in Pakistan can quote a different price, so check the price on your own platform "
               "before you trade. This is not financial advice.")


def coin_page(slug, code, name, title_name, intro, about, examples, extra_faq, amount=1, h1=None, desc=None):
    path = "/crypto/%s-to-pkr" % slug
    return {
        "slug": "%s-to-pkr" % slug, "path": path, "base": "currency-crypto-converter", "kind": "crypto",
        "title": "%s to PKR: %s Price in Pakistan | FreeHandyly" % (code, name),
        "desc": desc or ("Convert %s to Pakistani rupees (PKR) with a free live converter. See the %s price in PKR today, "
                         "try any amount and compare other coins." % (name, name)),
        "h1": h1 or "%s to PKR: %s Price in Pakistan Today" % (code, name),
        "lead": intro,
        "crumb": "%s to PKR" % code,
        "parent": ("/tools/crypto-to-pkr", "Crypto Price in Pakistan"),
        "preset": {"kind": "crypto", "from": code, "to": "PKR", "amount": amount},
        "sections": [
            ("How to convert %s to PKR" % code, [
                "The converter above is already set to %s and PKR. Type how many coins you have in the amount box and the value in "
                "Pakistani rupees appears at once. To see what a single coin costs, enter 1. Use the swap button to go the other "
                "way, from rupees to %s, or pick another currency in the To box." % (code, code),
                "The price is worked out from the latest USD price of %s and the daily USD to PKR rate. %s" % (name, CRYPTO_NOTE),
            ]),
            ("About %s" % name, about),
            ("Common %s amounts in PKR" % code, examples),
        ],
        "faqs": [
            ("What is the %s price in Pakistan today?" % name,
             "The converter on this page shows the current %s price in Pakistani rupees. It updates whenever the page loads new rates, and the time of the last update is printed under the result." % name),
            ("How do I convert %s to PKR?" % code,
             "Enter the amount of %s, keep PKR in the To box and read the result. For one coin, type 1." % code),
        ] + extra_faq + [
            ("Why is the price on my exchange different?",
             "This page uses international market prices at the mid-market PKR rate. Pakistani exchanges and peer-to-peer markets add their own spread, fees and local demand, so the price you pay or receive can differ."),
        ],
        "related": [
            ("/tools/crypto-to-pkr", "Crypto Price in Pakistan", "All major coins in PKR"),
            ("/tools/currency-crypto-converter", "Currency & Crypto Converter", "150+ currencies and coins"),
            ("/tools/percentage-calculator", "Percentage Calculator", "Profit, loss and percent change"),
        ],
    }


COINS = [
    coin_page("btc", "BTC", "Bitcoin", "Bitcoin",
              "Check the Bitcoin (BTC) price in Pakistani rupees and convert any amount of BTC to PKR, using recently updated rates.",
              ["Bitcoin was launched in 2009 and is capped at 21 million coins. One bitcoin is worth a lot, so most people deal in fractions of a coin. "
               "BTC can be divided down to eight decimal places, and the smallest unit is called a satoshi.",
               "Because the price is usually quoted in US dollars, the rupee value moves with two things at once: the Bitcoin price and the USD to PKR rate."],
              ["<p>Typical amounts people check: 0.001 BTC, 0.01 BTC, 0.1 BTC and 1 BTC. Type any of them into the converter. For tiny amounts, see our <a href=\"/crypto/satoshi-to-pkr\">satoshi to PKR</a> page.</p>"],
              [("How many satoshis are in one Bitcoin?", "One Bitcoin is 100,000,000 satoshis, so 1 satoshi is 0.00000001 BTC.")],
              h1="Bitcoin (BTC) to PKR: Bitcoin Price in Pakistan Today"),
    coin_page("eth", "ETH", "Ethereum", "Ethereum",
              "Convert Ethereum (ETH) to Pakistani rupees and see today's ETH price in PKR, from 0.0001 ETH up to large amounts.",
              ["Ethereum launched in 2015 and runs smart contracts, which are programs that apps, tokens and NFTs are built on. Network fees are paid in ETH, "
               "so many people hold a small balance just to cover them.",
               "ETH is divisible to 18 decimal places. Fees are often quoted in gwei, a billionth of one ETH, which is why people look up very small amounts such as 0.0001 ETH."],
              ["<p>Popular searches are 0.0001 ETH, 0.002 ETH and 0.1 ETH in rupees. Enter any of these in the amount box, or enter 1 for the price of a whole coin.</p>"],
              [("How much is 0.1 ETH in PKR?", "Type 0.1 in the amount box with ETH and PKR selected. The result is 0.1 times the current ETH price in rupees.")],
              amount=1, h1="ETH to PKR: Ethereum Price in Pakistan Today"),
    coin_page("ltc", "LTC", "Litecoin", "Litecoin",
              "Convert Litecoin (LTC) to PKR and check the Litecoin price in Pakistani rupees today. Works for small amounts like 0.002 or 0.1 LTC.",
              ["Litecoin was created in 2011 as a lighter, faster alternative to Bitcoin. New blocks arrive about every two and a half minutes, and the supply is capped at 84 million coins.",
               "Because one LTC costs far less than one BTC, people often send and receive whole coins or tenths of a coin."],
              ["<p>Common amounts are 0.002 LTC, 0.1 LTC, 1 LTC and 10 LTC. Type the amount into the converter above and the PKR value appears instantly.</p>"],
              [("How do I convert 0.1 LTC to PKR?", "Pick LTC in From, PKR in To and enter 0.1. The converter multiplies 0.1 by the current LTC price in rupees.")],
              h1="LTC to PKR: Litecoin Price in Pakistan Today"),
    coin_page("xrp", "XRP", "XRP", "XRP",
              "Convert XRP to Pakistani rupees and see the XRP price in PKR today. Free converter for any number of XRP coins.",
              ["XRP is the coin of the XRP Ledger, a network built for fast, low-cost payments. The total supply is fixed at 100 billion coins, and a single XRP is worth much less than a bitcoin or an ether.",
               "Since one XRP is cheap, people usually deal in hundreds or thousands of coins at a time."],
              ["<p>Try 100 XRP, 500 XRP or 1,000 XRP in the converter above. The rupee total appears as you type.</p>"],
              [("How much is 1,000 XRP in rupees?", "Enter 1000 with XRP and PKR selected. The result is 1,000 times the current XRP price in PKR.")],
              amount=100, h1="XRP to PKR: XRP Price in Pakistan Today"),
    coin_page("xmr", "XMR", "Monero", "Monero",
              "Convert Monero (XMR) to PKR and check the Monero price in Pakistani rupees today. Free converter with live market prices.",
              ["Monero (XMR) is a privacy-focused coin that hides senders, receivers and amounts by default. Because of that, some exchanges do not list it, and where you can buy or sell it varies.",
               "The price here is the international market price for XMR converted to rupees, so it is a good reference when you compare offers."],
              ["<p>Popular amounts are 0.1 XMR, 0.5 XMR and 1 XMR. Enter the amount of Monero above to see the PKR value.</p>"],
              [("Can I buy Monero in Pakistan?", "That depends on the platform you use and on the rules in force at the time. Check the platform's terms and current local rules first. This page only shows reference prices.")],
              h1="Monero (XMR) to PKR: Monero Price in Pakistan Today"),
    coin_page("dash", "DASH", "Dash", "Dash",
              "Convert Dash (DASH) to Pakistani rupees and see today's Dash price in PKR with a free converter.",
              ["Dash began in 2014 as a fork of Bitcoin and focuses on fast, low-cost payments. It has been around for years, and it is still listed on a number of exchanges.",
               "To find the rupee value of your Dash, enter the number of coins in the converter. The result uses the latest Dash price in US dollars and the current USD to PKR rate."],
              ["<p>Try 1 DASH, 5 DASH or 10 DASH. If a price cannot be loaded for a coin, the converter says so instead of showing an old figure.</p>"],
              [("Is Dash the same as Bitcoin?", "No. Dash started as a fork of Bitcoin's code but it is a separate coin with its own price, supply and network.")],
              h1="DASH to PKR: Dash Price in Pakistan Today"),
    coin_page("satoshi", "BTC", "Satoshi", "Satoshi",
              "Convert satoshi to PKR. See what 1 satoshi, 100 sats or 1,000 sats are worth in Pakistani rupees using the live Bitcoin price.",
              ["A satoshi is the smallest unit of Bitcoin. One bitcoin equals 100,000,000 satoshis, so one satoshi is 0.00000001 BTC. Small amounts of Bitcoin, tips and fees are often quoted in sats.",
               "The converter is set to 0.00000001 BTC, which is exactly one satoshi. For 100 sats enter 0.000001, and for 1,000 sats enter 0.00001."],
              ["<p>Quick guide: 1 sat = 0.00000001 BTC, 100 sats = 0.000001 BTC, 1,000 sats = 0.00001 BTC, 100,000 sats = 0.001 BTC and 1,000,000 sats = 0.01 BTC. Type the BTC amount into the converter above.</p>"],
              [("How many satoshis are in one Bitcoin?", "There are 100,000,000 satoshis in one Bitcoin.")],
              amount="0.00000001", h1="Satoshi to PKR: What Is 1 Sat Worth in Rupees?"),
]
# fix the satoshi page: the From coin is BTC but the page is about satoshi
for _c in COINS:
    if _c["slug"] == "satoshi-to-pkr":
        _c["title"] = "Satoshi to PKR: 1 Sat in Rupees | FreeHandyly"
        _c["crumb"] = "Satoshi to PKR"
        _c["faqs"][0] = ("What is 1 satoshi in PKR?", "One satoshi is 0.00000001 BTC. The converter above is preset to that amount, so the result is the value of one satoshi in rupees at the current Bitcoin price.")
        _c["faqs"][1] = ("How do I convert satoshis to PKR?", "Divide the number of satoshis by 100,000,000 to get BTC, enter that in the amount box with BTC and PKR selected, and read the result.")
        _c["desc"] = "Convert satoshi to PKR. See what 1 sat, 100 sats or 1,000 sats are worth in Pakistani rupees, using the live Bitcoin price."

MEME = {
    "slug": "meme-coin-to-pkr", "path": "/crypto/meme-coin-to-pkr", "base": "currency-crypto-converter", "kind": "crypto",
    "title": "Meme Coin Price in PKR: Shiba Inu, Pepe, Doge | FreeHandyly",
    "desc": "Convert meme coins like Shiba Inu (SHIB), Pepe and Dogecoin to Pakistani rupees. Free live converter for large coin amounts.",
    "h1": "Meme Coin to PKR: Shiba Inu, Pepe and Dogecoin Prices",
    "lead": "Convert Shiba Inu, Pepe or Dogecoin to Pakistani rupees. These coins are worth very little each, so the converter is set up for big amounts.",
    "crumb": "Meme coin to PKR", "parent": ("/tools/crypto-to-pkr", "Crypto Price in Pakistan"),
    "preset": {"kind": "crypto", "from": "SHIB", "to": "PKR", "amount": 500},
    "sections": [
        ("How to check a meme coin price in PKR", [
            "The converter is set to Shiba Inu (SHIB) and PKR with an amount of 500. To check a different coin, change the From box to PEPE or DOGE. To see a bigger amount, type it in, for example 1,000,000.",
            "Meme coins are worth a tiny fraction of a rupee each, which is why people convert them in thousands or millions at a time. " + CRYPTO_NOTE]),
        ("Which meme coins are supported", [
            "Shiba Inu (SHIB), Pepe (PEPE) and Dogecoin (DOGE) are in the list. Other meme coins are not available in this converter, and the page does not guess a price for them."]),
        ("A note on risk", [
            "Meme coin prices can move by double digits in a single day and many have no use beyond trading. Only treat the figure here as a snapshot, and never spend money you cannot afford to lose."]),
    ],
    "faqs": [
        ("How much is 500 meme coins in PKR?", "It depends on which coin you mean. Choose SHIB, PEPE or DOGE in the From box, type 500 and read the PKR result."),
        ("Why is a meme coin worth so little?", "Each coin of Shiba Inu or Pepe has a very large supply, so one coin is priced at a tiny fraction of a dollar. That is why amounts are counted in thousands or millions."),
        ("Is Dogecoin a meme coin?", "Yes. Dogecoin began in 2013 as a joke based on a popular meme and is one of the oldest meme coins."),
        ("Can I convert other meme coins here?", "Only the coins listed in the From box. If a coin is missing, there is no verified price for it on this page."),
    ],
    "related": [("/tools/crypto-to-pkr", "Crypto Price in Pakistan", "All major coins in PKR"),
                ("/crypto/btc-to-pkr", "BTC to PKR", "Bitcoin price in rupees"),
                ("/tools/percentage-calculator", "Percentage Calculator", "Profit, loss and percent change")],
}

HUB = {
    "slug": "crypto-to-pkr", "path": "/tools/crypto-to-pkr", "base": "currency-crypto-converter", "kind": "crypto",
    "title": "Cryptocurrency Price in Pakistan Today (PKR) | FreeHandyly",
    "desc": "Live cryptocurrency prices in Pakistan in PKR: Bitcoin, Ethereum, XRP, Litecoin, Monero and more. Free crypto to PKR converter.",
    "h1": "Cryptocurrency Price in Pakistan Today (PKR)",
    "lead": "See Bitcoin, Ethereum, XRP, Litecoin, Monero and other coins in Pakistani rupees, and convert any amount of crypto to PKR.",
    "crumb": "Crypto price in Pakistan", "parent": None,
    "preset": {"kind": "crypto", "from": "BTC", "to": "PKR", "amount": 1},
    "sections": [
        ("Crypto prices in PKR, all in one place", [
            "The table below the converter lists each supported coin with its price in Pakistani rupees and in US dollars. Each price is the international USD price of the coin multiplied by the current USD to PKR rate. " + CRYPTO_NOTE,
            "Use the converter for any amount. Pick a coin in From, keep PKR in To and type how many coins you have."]),
        ("Pages for single coins", [
            "If you only need one coin, these pages are set up with the right pair: "
            "<a href=\"/crypto/btc-to-pkr\">Bitcoin (BTC)</a>, <a href=\"/crypto/eth-to-pkr\">Ethereum (ETH)</a>, <a href=\"/crypto/ltc-to-pkr\">Litecoin (LTC)</a>, "
            "<a href=\"/crypto/xrp-to-pkr\">XRP</a>, <a href=\"/crypto/xmr-to-pkr\">Monero (XMR)</a>, <a href=\"/crypto/dash-to-pkr\">Dash</a>, "
            "<a href=\"/crypto/satoshi-to-pkr\">satoshi</a> and <a href=\"/crypto/meme-coin-to-pkr\">meme coins</a>."]),
        ("Why prices differ between sources", [
            "A coin trades on many exchanges at once, and each one has its own buyers and sellers. In Pakistan, peer-to-peer trading adds another layer. The figure on this page is a reference point, not a quote you can trade at."]),
    ],
    "faqs": [
        ("What is the Bitcoin price in Pakistan today?", "The table on this page shows Bitcoin in rupees and dollars. It is the international price converted at the current USD to PKR rate."),
        ("How often are the crypto prices updated?", "Crypto prices are refreshed about every two minutes from a public price feed. The time of the last update is shown under the converter."),
        ("Which cryptocurrencies are listed?", "Bitcoin, Ethereum, Tether, BNB, Solana, XRP, Dogecoin, Litecoin, Cardano, TRON, USD Coin, Polkadot, Monero, Shiba Inu, Pepe, Bitcoin Cash, Avalanche, Chainlink and Dash."),
        ("Is this the price on Pakistani exchanges?", "No. Local exchanges and peer-to-peer sellers set their own prices, so always check the price on your platform."),
        ("Is this financial advice?", "No. It is a reference tool only."),
    ],
    "related": [("/tools/currency-crypto-converter", "Currency & Crypto Converter", "150+ currencies and coins"),
                ("/crypto/btc-to-pkr", "BTC to PKR", "Bitcoin price in rupees"),
                ("/crypto/eth-to-pkr", "ETH to PKR", "Ethereum price in rupees")],
}

IG_SIZES = [("/tools/instagram-profile-picture-resizer", "Instagram Profile Picture Resizer", "320 x 320 circle-safe DP"),
            ("/tools/instagram-post-resizer", "Instagram Post Resizer", "4:5, square and landscape"),
            ("/tools/instagram-story-resizer", "Instagram Story Resizer", "1080 x 1920 for Story and Reels")]

RESIZERS = [
    {"slug": "instagram-profile-picture-resizer", "path": "/tools/instagram-profile-picture-resizer", "base": "social-media-image-resizer", "kind": "resizer",
     "title": "Instagram Profile Picture Resizer | FreeHandyly",
     "desc": "Resize any photo into an Instagram profile picture (DP). Square 320 x 320 size, crop the face into the circle and download free.",
     "h1": "Instagram Profile Picture Resizer",
     "lead": "Turn any photo into a perfect Instagram DP. The size is preset to 320 x 320 pixels, and you can move the crop box so your face sits in the middle of the circle.",
     "crumb": "Instagram profile picture resizer", "parent": ("/tools/social-media-image-resizer", "Social Media Image Resizer"),
     "preset": {"kind": "resizer", "index": 5, "fit": "manual"},
     "sections": [
         ("The right size for an Instagram profile picture", [
             "Instagram shows your profile picture as a circle, but you upload a square. Use at least 320 x 320 pixels so the photo stays sharp on large screens. The tool is already set to this size, and a larger square such as 1080 x 1080 also works if you want extra detail.",
             "Because the corners are cut off by the circle, keep your face and anything important near the middle of the picture."]),
         ("How to resize your photo", [
             "Choose or drop your photo above. The crop box appears and you can drag it to centre your face, and use the zoom slider to get closer. When it looks right, press Download. The file is created in your browser, so your photo is never uploaded.",
             "Pick PNG for the sharpest result, or JPG if you need a smaller file."]),
         ("Tips for a better DP", [
             "Use a well-lit photo with a plain background. Leave a little space above the head so it is not cut off by the circle. If you use a logo, put it on a solid colour square with generous padding."]),
     ],
     "faqs": [
         ("What size should an Instagram profile picture be?", "Upload a square of at least 320 x 320 pixels. Instagram crops it to a circle when it shows it."),
         ("Why is my profile picture blurry?", "Usually the original is too small or was compressed several times. Start from the biggest copy you have, resize it here, and save it as PNG."),
         ("Can I use a non-square photo?", "Yes. Use the crop box to choose the square part you want, or switch the Fit mode to add a background around the picture."),
         ("Are my photos uploaded anywhere?", "No. The resizing happens in your browser and the file never leaves your device.")],
     "related": IG_SIZES[1:] + [("/tools/social-media-image-resizer", "Social Media Image Resizer", "All platforms and sizes")]},
    {"slug": "instagram-post-resizer", "path": "/tools/instagram-post-resizer", "base": "social-media-image-resizer", "kind": "resizer",
     "title": "Instagram Post Resizer: 4:5, Square & Landscape | FreeHandyly",
     "desc": "Resize photos for Instagram posts: portrait 1080 x 1350, square 1080 x 1080 or landscape. Free online tool, no uploads, no signup.",
     "h1": "Instagram Post Resizer (4:5, Square and Landscape)",
     "lead": "Fit any picture to an Instagram post without cropping out the important part. The tool opens at the 4:5 portrait size, and you can switch to square or landscape in one click.",
     "crumb": "Instagram post resizer", "parent": ("/tools/social-media-image-resizer", "Social Media Image Resizer"),
     "preset": {"kind": "resizer", "index": 0, "fit": "contain"},
     "sections": [
         ("Instagram post sizes", [
             "Portrait 4:5 at 1080 x 1350 uses the most space in the feed and is the usual choice. Square 1080 x 1080 is safe everywhere. Landscape 1080 x 566 is the shortest. Instagram's profile grid also shows posts as 3:4, which is 1080 x 1440, so keep the middle of the picture clear of text.",
             "Use the size menu in the tool to switch between them, or type your own width and height."]),
         ("Fit, fill or blur", [
             "If your picture does not match the shape, use the Fit mode box: <em>Fit inside</em> keeps the whole picture and adds a background colour, <em>Fit inside + blurred background</em> fills the gaps with a soft copy of the photo, <em>Fill and crop</em> covers the frame, and <em>Manual crop</em> lets you drag the crop box yourself."]),
         ("Before you post", [
             "Export as JPG at around 90 per cent quality for a good balance between sharpness and file size. Check that text sits well inside the edges, because the grid preview trims the sides."]),
     ],
     "faqs": [
         ("What is the best size for an Instagram post?", "1080 x 1350 pixels (4:5) for photos that should take the most space, or 1080 x 1080 for a square."),
         ("How do I stop Instagram cropping my photo?", "Resize it to one of Instagram's supported shapes first. Use the Fit inside mode if you want to keep the whole picture."),
         ("Does resizing lower the quality?", "Resizing to 1080 pixels wide keeps photos sharp on phones. Start from the original file and export at high quality."),
         ("Can I resize several photos?", "Process them one at a time. Each download is named with the new size.")],
     "related": [IG_SIZES[0], IG_SIZES[2], ("/tools/image-compressor", "Image Compressor", "Shrink the file size")]},
    {"slug": "instagram-story-resizer", "path": "/tools/instagram-story-resizer", "base": "social-media-image-resizer", "kind": "resizer",
     "title": "Instagram Story & Reel Resizer 1080x1920 | FreeHandyly",
     "desc": "Resize any photo to the Instagram Story and Reel size, 1080 x 1920 (9:16). Add a blurred background, no uploads, free.",
     "h1": "Instagram Story and Reel Resizer (1080 x 1920)",
     "lead": "Make any picture fit a full-screen Story, Reel or TikTok cover. The tool opens at 1080 x 1920 pixels, the 9:16 size.",
     "crumb": "Instagram story resizer", "parent": ("/tools/social-media-image-resizer", "Social Media Image Resizer"),
     "preset": {"kind": "resizer", "index": 4, "fit": "blur"},
     "sections": [
         ("The Story and Reel size", [
             "Stories, Reels, TikTok and YouTube Shorts all use a tall 9:16 frame of 1080 x 1920 pixels. A landscape photo placed in this frame leaves empty space, so the tool opens with the blurred-background fit mode, which fills the space with a soft copy of your picture instead of plain bars."]),
         ("Keep text in the safe area", [
             "The app puts buttons and your name over the top and bottom of a Story. Keep text and faces away from roughly the top 250 and bottom 340 pixels so nothing is covered."]),
         ("Step by step", [
             "Choose a photo, check the preview, change the fit if you prefer bars or a crop, and press Download. A JPG is fine for Stories, and PNG is better for graphics with text."]),
     ],
     "faqs": [
         ("What size is an Instagram Story?", "1080 x 1920 pixels with a 9:16 aspect ratio."),
         ("Is the Reel size the same as a Story?", "Yes. Reels and Stories both use 1080 x 1920. Reel covers are shown in the grid as a 3:4 crop, so keep the key part of the cover in the middle."),
         ("Can I use a landscape photo for a Story?", "Yes. Use Fit inside (with or without the blurred background) to show the whole photo, or Fill and crop to cover the tall frame."),
         ("Does this resize videos?", "No, this page is for images. For videos use the <a href=\"/tools/tiktok-video-resizer\">TikTok and Reels video resizer</a>.")],
     "related": [IG_SIZES[0], IG_SIZES[1], ("/tools/tiktok-video-resizer", "TikTok Video Resizer", "Resize videos to 9:16")]},
]

VIDEOS = [
    {"slug": "tiktok-video-resizer", "path": "/tools/tiktok-video-resizer", "base": "video-resizer", "kind": "video",
     "title": "TikTok Video Resizer: 1080x1920 9:16 | FreeHandyly",
     "desc": "Resize a video for TikTok, Reels and Shorts to 1080 x 1920 (9:16). Add bars, crop or stretch. Free, and your file stays on your device.",
     "h1": "TikTok Video Resizer (9:16, 1080 x 1920)",
     "lead": "Convert any video to the vertical TikTok shape. The size is preset to 1080 x 1920, and nothing is uploaded: the video is processed in your browser.",
     "crumb": "TikTok video resizer", "parent": ("/tools/video-resizer", "Video Resizer"),
     "preset": {"kind": "video", "w": 1080, "h": 1920},
     "sections": [
         ("The TikTok video size", [
             "TikTok, Instagram Reels and YouTube Shorts all play best at 1080 x 1920 pixels, a 9:16 vertical frame. A horizontal video shown in that frame needs either bars, a crop, or stretching, and you can choose which one in the tool."]),
         ("Bars, crop or stretch", [
             "<em>Keep the whole picture, add black bars</em> shows everything, <em>Fill the frame, crop the edges</em> fills the screen and cuts the sides, and <em>Stretch to fit</em> fills the screen but distorts the picture. For most videos the crop option looks best, and the bars option is safest when nothing may be cut off."]),
         ("Before you upload to TikTok", [
             "Keep titles and captions away from the very top and bottom of the frame, since TikTok puts buttons and text there. Long videos take longer to process, because the work happens on your own device."]),
     ],
     "faqs": [
         ("What size should a TikTok video be?", "1080 x 1920 pixels, with a 9:16 aspect ratio."),
         ("Can I resize a landscape video for TikTok?", "Yes. Choose the crop option to fill the vertical frame, or the black-bars option to keep the whole picture."),
         ("Is my video uploaded?", "No. It is processed in your browser and never leaves your device."),
         ("Which formats work?", "MP4, MOV, WebM and MKV files can be chosen. The result is saved as a video you can upload straight to TikTok.")],
     "related": [("/tools/youtube-video-resizer", "YouTube Video Resizer", "16:9 for YouTube"),
                 ("/tools/video-trimmer", "Video & Audio Trimmer", "Cut the start and end"),
                 ("/tools/instagram-story-resizer", "Instagram Story Resizer", "Resize images to 9:16")]},
    {"slug": "youtube-video-resizer", "path": "/tools/youtube-video-resizer", "base": "video-resizer", "kind": "video",
     "title": "YouTube Video Resizer: 1080p 16:9 | FreeHandyly",
     "desc": "Resize a video to the YouTube size, 1920 x 1080 (1080p, 16:9), or smaller 720p and 480p. Free and private, no uploads.",
     "h1": "YouTube Video Resizer (1080p, 720p, 480p)",
     "lead": "Change a video to the standard YouTube size. The tool is set to 1920 x 1080 (16:9) and offers 720p, 480p and 360p as well.",
     "crumb": "YouTube video resizer", "parent": ("/tools/video-resizer", "Video Resizer"),
     "preset": {"kind": "video", "w": 1920, "h": 1080},
     "sections": [
         ("YouTube video sizes", [
             "YouTube's standard shape is 16:9. 1920 x 1080 is Full HD (1080p), 1280 x 720 is HD (720p) and 854 x 480 is 480p. YouTube Shorts use the vertical 1080 x 1920 size instead."]),
         ("Making a video smaller", [
             "A lower resolution gives a smaller file, which uploads faster. Pick 720p if a 1080p file is too large, or 480p for quick sharing. Going up in size does not add detail, so do not enlarge a small video."]),
         ("Shorts and other shapes", [
             "For Shorts, Reels and TikTok choose the 9:16 button in the tool, or use the <a href=\"/tools/tiktok-video-resizer\">TikTok video resizer</a> page."]),
     ],
     "faqs": [
         ("What is the best resolution for YouTube?", "1920 x 1080 (1080p) is the usual choice. Use 3840 x 2160 only if you shot in 4K."),
         ("What aspect ratio does YouTube use?", "16:9 for normal videos and 9:16 for Shorts."),
         ("Will resizing reduce the quality?", "Making a video smaller lowers the file size and detail a little. Resizing it larger does not add detail."),
         ("Is the video uploaded to a server?", "No. It stays on your device while it is processed.")],
     "related": [("/tools/tiktok-video-resizer", "TikTok Video Resizer", "9:16 for TikTok and Reels"),
                 ("/tools/video-trimmer", "Video & Audio Trimmer", "Cut a clip out of a video"),
                 ("/tools/social-media-image-resizer", "Social Media Image Resizer", "Thumbnail sizes for YouTube")]},
]

ENGAGEMENT = [
    {"slug": "instagram-engagement-rate-calculator", "path": "/tools/instagram-engagement-rate-calculator", "base": "engagement-rate-calculator", "kind": "none",
     "title": "Instagram Engagement Rate Calculator | FreeHandyly",
     "desc": "Calculate your Instagram engagement rate from likes, comments, shares and saves. See the formula, a rating and how you compare.",
     "h1": "Instagram Engagement Rate Calculator",
     "lead": "Enter your followers and the likes, comments, shares and saves on your posts to get your Instagram engagement rate, with the formula shown.",
     "crumb": "Instagram engagement rate calculator", "parent": ("/tools/engagement-rate-calculator", "Engagement Rate Calculator"),
     "preset": {"kind": "none"},
     "sections": [
         ("How Instagram engagement rate is worked out", [
             "The formula is the average number of interactions per post divided by your followers, times 100. Interactions here are likes, comments, shares and saves. For example, 540 interactions on average with 12,000 followers gives 4.5 per cent."]),
         ("Followers or views?", [
             "Most people divide by followers. If you mostly post Reels, switch the Measure by box to Views, which shows how well a video held attention among the people who actually watched it."]),
         ("What is a good rate?", [
             "As a rough guide, under 1 per cent is low, 1 to 3 is average, 3 to 6 is good and above 6 is excellent. Rates usually fall as an account grows, so compare yourself with accounts of a similar size."]),
         ("Ways to improve it", [
             "Posts that ask a question, carousels and Reels that hold attention tend to earn more comments, saves and shares. Look at your top three posts from last month and make more like them."]),
     ],
     "faqs": [
         ("How do I calculate Instagram engagement rate?", "Add up the likes, comments, shares and saves, divide by the number of posts to get an average, divide that by your followers and multiply by 100."),
         ("What is a good Instagram engagement rate?", "Around 1 to 3 per cent is typical and above 3 per cent is considered good, though it varies by size and niche."),
         ("Should I include saves and shares?", "Yes, if you can see them. They are strong signals that people found a post useful. If you only have likes and comments, leave the others blank."),
         ("Can I use this for competitors?", "Yes, with public numbers. Use the likes and comments you can see on their recent posts and their follower count.")],
     "related": [("/tools/instagram-average-views-calculator", "Instagram Average Views Calculator", "Views per post and reach"),
                 ("/tools/instagram-caption-bio-generator", "Caption & Bio Generator", "Fancy fonts and captions"),
                 ("/tools/instagram-post-resizer", "Instagram Post Resizer", "Fit photos to the feed")]},
    {"slug": "instagram-average-views-calculator", "path": "/tools/instagram-average-views-calculator", "base": "engagement-rate-calculator", "kind": "none",
     "title": "Instagram Average Views Calculator | FreeHandyly",
     "desc": "Work out the average views per post or Reel from your total views, plus your view rate against followers. Free for creators.",
     "h1": "Instagram Average Views Calculator",
     "lead": "Add your total views and the number of posts to find the average views per post or Reel, and compare it with your follower count.",
     "crumb": "Instagram average views calculator", "parent": ("/tools/engagement-rate-calculator", "Engagement Rate Calculator"),
     "preset": {"kind": "none"},
     "sections": [
         ("What average views tell you", [
             "Average views per post is the total views divided by the number of posts. It is the number brands ask for most often when they talk about an influencer's reach. Use the Average views card in the calculator above, and optionally add your followers to see the view rate."]),
         ("View rate against followers", [
             "Divide the average views by followers and multiply by 100 to get the view rate. A rate near 100 per cent means most followers see your posts, and a rate far above it means your content is reaching people who do not follow you."]),
         ("Tips for a fair number", [
             "Use the same kind of content for each calculation, because Reels, photos and Stories get very different views. Use the last 10 to 20 posts, and leave out the one outlier that went viral if you want a typical figure."]),
     ],
     "faqs": [
         ("How do I calculate average views on Instagram?", "Add up the views on your recent posts or Reels and divide by the number of posts."),
         ("Is average views the same as reach?", "No. A view counts each time a post is played or seen, while reach counts unique accounts. One person watching twice adds two views but one reach."),
         ("What is a good view rate?", "It varies by content type and account size. Compare your own rate over time and against similar accounts."),
         ("Can I calculate engagement here too?", "Yes. The engagement rate and video retention calculators sit on the same page.")],
     "related": [("/tools/instagram-engagement-rate-calculator", "Instagram Engagement Rate Calculator", "Likes, comments, saves"),
                 ("/tools/engagement-rate-calculator", "Engagement Rate Calculator", "All three calculators"),
                 ("/tools/percentage-calculator", "Percentage Calculator", "Percent change and ratios")]},
]

PERCENT = [
    {"slug": "sales-percentage-calculator", "path": "/tools/sales-percentage-calculator", "base": "percentage-calculator", "kind": "percentage",
     "title": "Sales Percentage Calculator: % of Sales | FreeHandyly",
     "desc": "Find what percent of total sales a product, region or ad budget makes up, and the percentage change in sales. Free and instant.",
     "h1": "Sales Percentage Calculator",
     "lead": "Work out what percent of your total sales one item makes up, compare ad spend with sales, or find the percentage change between two months.",
     "crumb": "Sales percentage calculator", "parent": ("/tools/percentage-calculator", "Percentage Calculator"),
     "preset": {"kind": "percentage", "first": "is"},
     "sections": [
         ("Percent of sales", [
             "To find what share of total sales a product made, use the first calculator: enter the product's sales in the first box and the total sales in the second. For example, 3,500 out of 12,000 is 29.17 per cent."]),
         ("Ad percentage and cost of sales", [
             "To see how much of your sales you spend on advertising, enter the ad spend and the sales figure the same way. If you spent 800 to make 10,000, that is 8 per cent."]),
         ("Sales growth", [
             "To compare two periods, use the percentage change calculator further down: enter last month's sales as the old value and this month's as the new value. A positive result is growth, and a negative result is a drop."]),
         ("Commission", [
             "To work out a commission, use the first box of the percentage-of calculator (what is X per cent of Y) and enter the commission rate and the sale amount."]),
     ],
     "faqs": [
         ("How do I calculate percent of sales?", "Divide the part by the total sales and multiply by 100."),
         ("How do I calculate sales percentage growth?", "Subtract last period's sales from this period's, divide by last period's sales and multiply by 100."),
         ("What is an ad percentage?", "It is the share of sales spent on advertising: ad spend divided by sales, times 100."),
         ("How do I find a sales commission?", "Multiply the sale amount by the commission rate and divide by 100.")],
     "related": [("/tools/percentage-calculator", "Percentage Calculator", "All percentage tools"),
                 ("/tools/freelance-hourly-rate-calculator", "Freelance Hourly Rate Calculator", "Price your work"),
                 ("/tools/currency-crypto-converter", "Currency & Crypto Converter", "Convert between currencies")]},
]

CAPTIONS = [
    {"slug": "instagram-bio-generator", "path": "/tools/instagram-bio-generator", "base": "instagram-caption-bio-generator", "kind": "tab",
     "title": "Instagram Bio Generator: Ideas & Fancy Fonts | FreeHandyly",
     "desc": "Create an Instagram bio in seconds. Add your name and what you do, pick a style, use fancy fonts and check the 150-character limit.",
     "h1": "Instagram Bio Generator",
     "lead": "Write a bio that fits Instagram's 150-character limit. Add your name and what you do, pick a style and copy it, with fancy fonts if you like.",
     "crumb": "Instagram bio generator", "parent": ("/tools/instagram-caption-bio-generator", "Caption & Bio Generator"),
     "preset": {"kind": "tab", "tab": "bio"},
     "sections": [
         ("How to write a good Instagram bio", [
             "A strong bio says who you are, what you do and what to do next, in under 150 characters. Use the Bio tab above: type your name or brand and what you do, and the tool builds several versions to copy."]),
         ("Fancy fonts and spacing", [
             "Switch to the Font styles tab to turn your bio into bold, script or other styled text. Styled text uses special characters, so keep key words such as your name in plain text as well, so people and search can find you."]),
         ("A simple structure that works", [
             "Line one: what you do. Line two: a proof point or a personal touch. Line three: a call to action such as 'New videos every Friday' or 'Order below'. A few emojis can mark each line, but do not overdo them."]),
     ],
     "faqs": [
         ("How many characters can an Instagram bio have?", "150 characters. The tool shows a live counter so you can stay within the limit."),
         ("How do I get a fancy font in my Instagram bio?", "Create the text in the Font styles tab, copy it and paste it into your bio in the Instagram app."),
         ("Can I add line breaks?", "Yes. Instagram supports new lines in a bio, and the generated bios already use them."),
         ("Is this free?", "Yes, with no signup. Everything runs in your browser.")],
     "related": [("/tools/instagram-caption-generator", "Instagram Caption Generator", "Captions by topic and tone"),
                 ("/tools/instagram-profile-picture-resizer", "Instagram Profile Picture Resizer", "Match your DP"),
                 ("/tools/instagram-engagement-rate-calculator", "Engagement Rate Calculator", "Check your rate")]},
    {"slug": "instagram-caption-generator", "path": "/tools/instagram-caption-generator", "base": "instagram-caption-bio-generator", "kind": "tab",
     "title": "Instagram Caption Generator by Topic & Tone | FreeHandyly",
     "desc": "Generate Instagram caption ideas for any topic in a fun, inspirational, professional or minimal tone. Free, copy in one click.",
     "h1": "Instagram Caption Generator",
     "lead": "Type a topic, choose a tone and get caption ideas you can copy straight into Instagram, TikTok or X.",
     "crumb": "Instagram caption generator", "parent": ("/tools/instagram-caption-bio-generator", "Caption & Bio Generator"),
     "preset": {"kind": "tab", "tab": "caption"},
     "sections": [
         ("How to use the caption generator", [
             "Enter a topic such as coffee, travel or fitness, choose a tone and press Generate captions. Turn emojis on or off, and press the button again for a new set of ideas. Press the Copy button next to a caption to copy it."]),
         ("Make the caption your own", [
             "Treat the result as a starting point. Add a detail only you know, such as a place, a name or what happened, because personal captions earn more comments than generic ones."]),
         ("What makes a caption work", [
             "Put the hook in the first line, because Instagram cuts the rest behind 'more'. Ask one clear question or give one call to action, and keep hashtags to a handful that really match the post."]),
     ],
     "faqs": [
         ("How long can an Instagram caption be?", "Up to 2,200 characters, but only the first line or two show before the 'more' link."),
         ("How many hashtags should I use?", "A few relevant ones work better than a long list. Put them at the end of the caption or in the first comment."),
         ("Can I pick the tone?", "Yes. Choose fun, inspirational, professional or minimal."),
         ("Do the captions repeat?", "The tool mixes templates, so pressing Generate again gives different options, though similar ideas can come up.")],
     "related": [("/tools/instagram-bio-generator", "Instagram Bio Generator", "Bios up to 150 characters"),
                 ("/tools/instagram-post-resizer", "Instagram Post Resizer", "Fit photos to the feed"),
                 ("/tools/word-counter", "Word & Character Counter", "Check caption length")]},
]

HEALTH = [
    {"slug": "bmi-calculator-kg", "path": "/tools/bmi-calculator-kg", "base": "bmi-calculator", "kind": "bmi",
     "title": "BMI Calculator in KG and CM | FreeHandyly",
     "desc": "Calculate your BMI from weight in kilograms and height in centimetres. See your category with WHO or South Asian cut-offs. Free.",
     "h1": "BMI Calculator in KG (Weight in Kilograms, Height in CM)",
     "lead": "Enter your weight in kilograms and your height in centimetres to get your body mass index and your healthy weight range.",
     "crumb": "BMI calculator in kg", "parent": ("/tools/bmi-calculator", "BMI Calculator"),
     "preset": {"kind": "bmi", "units": "metric"},
     "sections": [
         ("How to calculate BMI in kg", [
             "BMI is your weight in kilograms divided by your height in metres, squared. For example, 70 kg at 170 cm is 70 divided by 1.7 times 1.7, which is about 24.2. The calculator does this for you: enter your weight in kg and your height in cm."]),
         ("Which ranges apply", [
             "The standard WHO ranges call a BMI of 18.5 to 24.9 healthy, 25 to 29.9 overweight and 30 and over obese. Many health bodies use lower cut-offs for people of South Asian background, since health risks can start at a lower BMI. Switch the Reference ranges box to see those."]),
         ("What BMI cannot tell you", [
             "BMI does not separate muscle from fat, and it does not show where fat is stored. Athletes can have a high BMI at a healthy weight. Use it as a starting point and talk to a doctor about your own health."]),
     ],
     "faqs": [
         ("How do I calculate BMI in kg?", "Divide your weight in kilograms by your height in metres squared."),
         ("What is a normal BMI?", "18.5 to 24.9 on the standard scale. South Asian ranges use a lower upper limit."),
         ("Can I use pounds and feet instead?", "Yes. Change Units to Imperial."),
         ("Is BMI accurate for everyone?", "No. It is a screening number only, and it does not apply to children, pregnancy or people with high muscle mass.")],
     "related": [("/tools/bmi-calculator", "BMI Calculator", "Metric and imperial"),
                 ("/tools/water-intake-calculator", "Water Intake Calculator", "How much water to drink"),
                 ("/tools/calorie-water-calculator", "Calorie & Water Calculator", "Daily calories")]},
    {"slug": "water-intake-calculator", "path": "/tools/water-intake-calculator", "base": "calorie-water-calculator", "kind": "none",
     "title": "Daily Water Intake Calculator | FreeHandyly",
     "desc": "Find how much water to drink each day from your weight, exercise and climate. Includes how water fits into weight loss. Free.",
     "h1": "Daily Water Intake Calculator",
     "lead": "Enter your weight, exercise and climate to see how much water to aim for each day, along with an estimate of your daily calories.",
     "crumb": "Water intake calculator", "parent": ("/tools/calorie-water-calculator", "Calorie & Water Calculator"),
     "preset": {"kind": "none"},
     "sections": [
         ("How much water should you drink", [
             "A common starting point is about 35 ml of water per kilogram of body weight. A 70 kg person would aim for roughly 2.5 litres a day. The calculator adds extra for exercise and for hot or humid weather."]),
         ("Water and weight loss", [
             "Water does not burn fat by itself, but drinking a glass before meals can help some people feel fuller, and swapping sugary drinks for water cuts calories. Use the Goal box to see calories for weight loss alongside your water target."]),
         ("Signs you may need more", [
             "Dark yellow urine, a dry mouth, headaches and tiredness can all be signs of low fluid intake. Tea, milk, soup and fruit count towards the total. People with kidney or heart conditions should follow their doctor's advice rather than this estimate."]),
     ],
     "faqs": [
         ("How much water should I drink a day?", "A starting point is about 35 ml per kilogram of body weight, plus more when you exercise or the weather is hot."),
         ("How much water should I drink to lose weight?", "There is no special amount. Aim for your normal daily target, and use water in place of sugary drinks."),
         ("Does tea count as water?", "Yes, most of it does. So do soup, milk and water-rich foods like fruit."),
         ("Can you drink too much water?", "Yes, though it is rare. Drinking very large amounts in a short time can be harmful.")],
     "related": [("/tools/calorie-water-calculator", "Calorie & Water Calculator", "Calories and water together"),
                 ("/tools/bmi-calculator-kg", "BMI Calculator in KG", "Weight in kilograms"),
                 ("/tools/age-calculator", "Age Calculator", "Exact age and date difference")]},
]

PAGES = [HUB] + COINS + [MEME] + RESIZERS + VIDEOS + ENGAGEMENT + PERCENT + CAPTIONS + HEALTH
