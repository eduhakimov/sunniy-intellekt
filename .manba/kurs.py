# -*- coding: utf-8 -*-
# «Sun’iy intellekt» — mualliflik kursi. Rasmiy fan dasturi yo‘q: mavzular va rejalar muallif tomonidan tuzilgan (2026-yil noyabr).
FAN = {
    "nom": "Sun’iy intellekt: zamonaviy AI vositalaridan foydalanish",
    "kod": "mualliflik kursi",
    "yonalish": "Barcha yo‘nalishlar uchun (fakultativ kurs)",
    "shakl": "kunduzgi va sirtqi",
    "kurs": "1–4-kurslar", "semestr": "istalgan semestr", "kredit": "—",
    "soat": "48 soat: 24 soat ma’ruza, 24 soat amaliy + mustaqil ta’lim",
    "manba": "Mualliflik dasturi (rasmiy fan dasturi asosida emas)",
    "tuzuvchi": "Hakimov Bahtiyorjon Muzaffar o‘g‘li",
    "maqsad": "Talabalarga sun’iy intellekt (AI) nima ekanini, katta til modellari qanday ishlashini, asosiy atama va tushunchalarni, prompt injiniring usullarini, eng ommabop AI vositalaridan (Claude, ChatGPT, Gemini, Microsoft Copilot, DeepSeek) o‘qish va kasbiy faoliyatda samarali, xavfsiz va axloqiy foydalanishni, shuningdek AI bilan bog‘liq xavf va imkoniyatlarni xolis baholashni o‘rgatish.",
}
AMALIY_TUR = "amaliy"
MARUZA = [
    (2, "Sun’iy intellekt nima va u nima uchun kerak", [
        "Sun’iy intellekt tushunchasi va kundalik hayotdagi misollar",
        "Tor sun’iy intellekt, umumiy sun’iy intellekt (AGI) va superintellekt",
        "Nima uchun AI kerak: vaqt, sifat va yangi imkoniyatlar",
    ]),
    (2, "Sun’iy intellekt tarixi: Turing testidan bugungi chatbotlargacha", [
        "Ilk g‘oyalar: Alan Turing, Dartmut konferensiyasi va birinchi dasturlar",
        "AI «qish»lari, ekspert tizimlar va mashinali o‘qitishning qaytishi",
        "Chuqur o‘qitish inqilobi: ImageNet, AlphaGo va Transformer",
        "Katta til modellari davri: ChatGPT dan bugungi kungacha",
    ]),
    (2, "Mashinali o‘qitish va neyron tarmoqlar qanday ishlaydi", [
        "Mashinali o‘qitish: dasturni yozish emas, ma’lumotdan o‘rgatish",
        "Neyron va neyron tarmoq: og‘irliklar, qatlamlar, faollashtirish",
        "Model, parametrlar, o‘qitish (training) va xulosa chiqarish (inference)",
    ]),
    (2, "Katta til modellari (LLM) va tokenlar", [
        "LLM nima: keyingi tokenni bashorat qiluvchi model",
        "Token va tokenizatsiya: nega o‘zbekcha matn ko‘proq token oladi",
        "Kontekst oynasi va modelning «xotirasi»",
        "Temperatura va sampling: javob nega har safar boshqacha",
    ]),
    (2, "AI atamalari va tushunchalari: prompt, gallyutsinatsiya, agent, RAG", [
        "Prompt, system prompt va suhbat tuzilishi",
        "Gallyutsinatsiya, xolislik (bias) va bilim chegarasi (knowledge cutoff)",
        "Multimodal modellar, embedding va vektorli qidiruv",
        "Agent, RAG, fine-tuning va API",
    ]),
    (2, "Prompt injiniring asoslari", [
        "Prompt injiniring nima va nega u yangi savodxonlik",
        "Yaxshi prompt tuzilishi: rol, vazifa, kontekst, format, misollar",
        "Yomon va yaxshi promptlar: solishtirish va tahlil",
    ]),
    (2, "Prompt injiniringning ilg‘or usullari", [
        "Zero-shot, few-shot va namunalar bilan o‘rgatish",
        "Bosqichma-bosqich fikrlash, iteratsiya va prompt zanjirlari",
        "Prompt shablonlari, o‘z AI yordamchingiz va prompt injection xavfi",
    ]),
    (2, "Eng ommabop 5 ta AI vositasi: sharh, taqqoslash va tanlash", [
        "AI yordamchilar bozori: kim yaratadi va nega bunchalik ko‘p",
        "Claude, ChatGPT, Gemini, Microsoft Copilot va DeepSeek: kuchli va zaif tomonlari",
        "Bepul va pullik tariflar, cheklovlar va maxfiylik",
        "Qaysi vazifaga qaysi AI: taqqoslash jadvali va tanlash qoidalari",
    ]),
    (2, "Har bir sohada AI: ta’limdan qishloq xo‘jaligigacha", [
        "Ta’lim va ilm-fanda AI",
        "Dizayn, kontent, dasturlash va muhandislikda AI",
        "Tibbiyot, biznes va qishloq xo‘jaligida AI",
        "Har qanday kasbda AI bilan ishlash tartibi",
    ]),
    (2, "AI xavflari: odamlar nimadan qo‘rqadi", [
        "Ish o‘rinlari va iqtisodiyot: kim yo‘qotadi, kim yutadi",
        "Deepfake, dezinformatsiya va firibgarlik",
        "Maxfiylik, xolislik va mualliflik huquqi",
        "Xavfsizlik va nazorat muammosi: «qo‘rqinchli» ssenariylar qanchalik real",
    ]),
    (2, "Nega AIni endi to‘xtatib bo‘lmaydi va kelajak qanday bo‘ladi", [
        "Iqtisodiy va geosiyosiy poyga",
        "Ochiq modellar va texnologiyaning tarqalishi",
        "Tartibga solish: Yevropa Ittifoqi, AQSh, Xitoy va O‘zbekiston",
        "Kelajak kasblari va AI davrida kerak bo‘ladigan ko‘nikmalar",
    ]),
    (2, "AIdan xavfsiz, halol va mas’uliyatli foydalanish", [
        "AI javoblarini tekshirish qoidalari",
        "Shaxsiy ma’lumotlar va maxfiylik: AIga nimani yozmaslik kerak",
        "Akademik halollik: AI yordami va ko‘chirmachilik chegarasi",
        "Mas’uliyatli foydalanishning shaxsiy qoidalari",
    ]),
]
AMALIY = [
    (2, "Birinchi suhbat: AI yordamchi bilan tanishish. Hisob ochish va xavfsiz sozlamalar. Interfeys, suhbatlar va birinchi so‘rovlar."),
    (2, "Tokenlar va kontekst oynasi bilan ishlash. Matnni tokenlarga ajratish. Kontekst oynasi va narxni hisoblash."),
    (2, "Temperatura va sampling tajribalari. Ehtimollar va keyingi tokenni tanlash. Ijodiy va aniq vazifalar uchun sozlamalar."),
    (2, "Prompt quruvchi: rol, vazifa, kontekst, format. Yomon promptlarni tuzatish. Prompt sifatini baholash."),
    (2, "Claude bilan ishlash. Matn, hujjat va katta fayllar tahlili. Artifacts va Projects."),
    (2, "ChatGPT bilan ishlash. Suhbat, rasm va ovozli rejim. Maxsus GPT va xotira sozlamalari."),
    (2, "Gemini va Google ekotizimi. Gmail, Docs va Drive bilan ishlash. NotebookLM bilan manbalardan o‘rganish."),
    (2, "Microsoft Copilot va DeepSeek bilan ishlash. Copilot bilan Word, Excel va PowerPoint. DeepSeek va fikrlovchi modellar."),
    (2, "Gallyutsinatsiyani aniqlash va faktlarni tekshirish. Manbalarni tekshirish usullari. Perplexity va qidiruvli AI."),
    (2, "O‘qish uchun AI. Konspekt, test va kartochkalar tayyorlash. Til o‘rganish va ilmiy ish."),
    (2, "Kasbiy ish oqimlari. Rasm generatsiyasi uchun prompt yozish. Dasturlash, biznes va hujjatlar uchun AI."),
    (2, "Yakuniy loyiha: shaxsiy AI yordamchi. AI tanlash testi. System prompt yozish va loyihani himoya qilish."),
]
MUSTAQIL = [
    (4, "Kundalik hayotingizdagi 10 ta AI misolini topib, har biri qanday ishlashini qisqa izohlash"),
    (4, "AI tarixidan bitta voqea yoki shaxs haqida 1 sahifalik ma’lumotnoma tayyorlash"),
    (4, "O‘z sohangizdagi bitta vazifa uchun mashinali o‘qitish masalasini tavsiflash (ma’lumot, belgi, natija)"),
    (4, "Bir xil matnning o‘zbek, rus va ingliz tillaridagi token sonini solishtirib, xulosa yozish"),
    (4, "Shaxsiy AI lug‘ati: 30 ta atamani o‘z so‘zlaringiz bilan va misol bilan tushuntirish"),
    (4, "O‘z o‘qishingiz uchun 10 ta yaxshi prompt yozish va har birining natijasini baholash"),
    (4, "Few-shot va bosqichma-bosqich fikrlash usullari bilan 3 ta murakkab vazifani hal qilish"),
    (4, "Bitta vazifani 5 ta AI vositasida bajarib, natijalarni taqqoslash jadvalini tuzish"),
    (4, "O‘z kelajakdagi kasbingizda AI qo‘llanilishi bo‘yicha ish oqimini (workflow) chizish"),
    (4, "Bitta deepfake yoki AI orqali tarqatilgan yolg‘on xabar holatini tahlil qilish"),
    (4, "«AI va mening kasbim: 2030-yil» mavzusida esse yozish"),
    (4, "AIdan foydalanishning shaxsiy qoidalari (10 ta) va AI yordamini e’lon qilish namunasini tayyorlash"),
]
TN = [
    "Sun’iy intellekt, mashinali o‘qitish, neyron tarmoq va katta til modellarining ishlash tamoyillarini tushuntira oladi",
    "Token, kontekst oynasi, temperatura, gallyutsinatsiya, agent, RAG kabi atamalarni misollar bilan izohlay oladi",
    "Samarali promptlar yoza oladi va ularni bosqichma-bosqich yaxshilay oladi",
    "Claude, ChatGPT, Gemini, Microsoft Copilot va DeepSeek dan vazifaga mos ravishda foydalana oladi",
    "AI javoblarini tekshira oladi, maxfiylik va akademik halollik qoidalariga amal qiladi",
    "AI ning jamiyatga ta’siri, xavf va imkoniyatlarini xolis baholay oladi",
]
ADABIYOT = [
    "1. Russell S., Norvig P. Artificial Intelligence: A Modern Approach. 4th ed. Pearson, 2021.",
    "2. Mitchell M. Artificial Intelligence: A Guide for Thinking Humans. Farrar, Straus and Giroux, 2019.",
    "3. Mollick E. Co-Intelligence: Living and Working with AI. Portfolio, 2024.",
    "4. Anthropic. Prompt engineering overview — docs.anthropic.com",
    "5. OpenAI. Prompt engineering guide — platform.openai.com/docs",
    "6. Google. Prompting guide — ai.google.dev",
    "7. UNESCO. Guidance for generative AI in education and research, 2023.",
    "8. Yevropa Ittifoqi. Sun’iy intellekt to‘g‘risidagi qonun (EU AI Act), 2024.",
]
IZOH = "Rasmiy fan dasturi mavjud emas: kurs foydalanuvchi so‘rovi bilan mualliflik dasturi sifatida tuzilgan. AI vositalari haqidagi narx, model nomi va imkoniyatlar 2026-yil holatiga ko‘ra berilgan va tez o‘zgaradi."
DASTUR_IZOH = "Mualliflik dasturi: mavzular kurs muallifi tomonidan tuzilgan (2026)"
REJA_SARLAVHA = "Reja"
FOOT_DASTUR = "mualliflik kursi"
