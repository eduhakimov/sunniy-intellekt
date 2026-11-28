# QA jurnali — sunniy-intellekt

**Sana:** 2026-11-28. **Kim:** Claude (QA sessiyasi), subagentlar yordamida.

## Usul
- Har bir dars (o‘zbekcha) headless Chrome’da ochildi: konsol xatolari, barcha vidjet/test yechim bilan sinaldi (`sinov_brauzer.py`) — **0 xato**.
- 375px va 1366px kenglikda gorizontal toshish, singan rasm, profil sayt havolasi tekshirildi.
- Statik tekshiruv: reja.py bandlari ↔ h2 (hammasi mos), emoji, tashqi havolalar (`target=_blank`), rasmlar, Mustaqil ish.
- Mazmun: subagentlar har darsni faktik/test/imlo/syllabus bo‘yicha o‘qib chiqdi; har bir topilma manbada tekshirilib, keyin tuzatildi.
- Python yechimlari `tekshir.py` bilan qayta sinaldi.

## Umumiy tuzatishlar
- `tema.css`: tor ekran uchun «QA-mobil» bloki (select/pre/svg/code, vidjet jadvallari, tab qatorlari, grid min-width).
- Dvigatel CSS (pager, checklist, topbar, code) — dvigatel egasi tuzatdi.

## Manbadagi tuzatishlar (darslar/*.html)
- **m03**: «(masalan, Claude’da Haiku, Sonnet, Opus; Gemini’da Flash va Pro)» → «(masalan, 2026-yil holatiga ko‘ra Claude’da Haiku, Sonnet, Opus; Gemini’da Flash va Pro)»
- **m05**: «uchraydigan 60 dan ortiq atamani» → «uchraydigan 70 dan ortiq atamani»
- **m05**: «OpenAI Playground, Anthropic Console (2026-yil holatiga ko‘ra).» → «OpenAI Playground, Claude Console (Anthropic; 2026-yil holatiga ko‘ra).»
- **m06**: «prompt bor-yo‘g‘i 7 gapdan iborat.» → «prompt bor-yo‘g‘i 6 ta gapdan iborat.»
- **m06**: ««Siz professor siz» deb» → ««Siz professorsiz» deb»
- **m07**: «a04-amaliy mashg‘ulotning» → «4-amaliy mashg‘ulotning»
- **m08**: «yordamchi; Llama ochiq modellari asosida.» → «yordamchi; Meta’ning o‘z modellari (jumladan Llama oilasi) asosida (2026-yil holatiga ko‘ra).»
- **m08**: «Eslatma: imkoniyatlar 2026-yil holatiga ko‘ra, interfeys va model nomlari tez o‘zgaradi.» → «Eslatma: imkoniyatlar 2026-yil holatiga ko‘ra, interfeys va model nomlari tez o‘zgaradi. Vositalarning mamlakatlarda mav»
- **m09**: «(11-amaliyotda rasm» → «(11-amaliy mashg‘ulotda rasm»
- **m09**: «(8-amaliyotda Copilot bilan)» → «(8-amaliy mashg‘ulotda Copilot bilan)»
- **m11**: «asosiy qismi 2026-yil avgustdan (ayrim muddatlar o‘zgartirilishi muhokama qilinmoqda — ras» → «asosiy qismi 2026-yil avgustdan. 2026-yil iyulida qabul qilingan «Digital Omnibus» o‘zgartirishlari bilan yuqori xavfli »
- **m11**: «««AI va mening kasbim: 2030-yil» mavzusida esse yozish»» → ««AI va mening kasbim: 2030-yil» mavzusida esse yozish»
- **a03**: «Anthropic Consoleconsole.anthropic.com» → «Claude Console (Anthropic)platform.claude.com»
- **a01**: «1–3-ma’ruzalardan bilamizki, chatbot» → «1–4-ma’ruzalardan bilamizki, chatbot»
- **a04**: «natija sifatini o‘lchamaydi» → «natija sifatini o‘lchay olmaydi»
- **a05**: «Rasm yaratmaydi, limit bor,» → «Rasm yaratmaydi (2026-yil holatiga ko‘ra), limit bor,»
- **a06**: «ChatGPT — bozordagi eng ommabop AI yordamchi va» → «ChatGPT — 2026-yil holatiga ko‘ra bozordagi eng ommabop AI yordamchi va»
- **a07**: «Ko‘p yangi telefonlarda Gemini eski» → «Ko‘p yangi telefonlarda (2026-yil holatiga ko‘ra) Gemini eski»
- **a08**: «ChatGPT, Claude va Gemini — yopiq modellar: ular faqat kompaniya serverida ishlaydi» → «ChatGPT, Claude va Gemini — asosan yopiq modellar (2026-yil holatiga ko‘ra): ularning asosiy modellari faqat kompaniya s»
- **a09**: «5-ma’ruzadan eslang: til modeli» → «4-ma’ruzadan eslang: til modeli»
- **a09**: «Sizning bahoyingiz» → «Sizning bahongiz»
- **a09**: ««Navoiy 1520-yilda vafot etgan».» → ««Navoiy 1520-yilda vafot etgan» (bu — tekshirilishi kerak bo‘lgan da’vo; aslida 1501-yil).»
- **a10**: «sen xatoyimni ko‘rsat» → «sen xatoimni ko‘rsat»
- _faktlar.md: EU AI Act «Digital Omnibus» (2026-iyul) muddatlari va Claude Console nomi yangilandi (tekshirildi 2026-11-28).

## Ataylab o‘zgartirilmaganlar
- Tayanch iboralardagi ruscha/inglizcha muqobillar (masalan «Rus tilida: …») — MUALLIF_QOLLANMA qoidasi bo‘yicha (atama muqobili qavsda) ataylab.
- O‘zbekcha birliklar (Gs, MGs, GGs) — o‘zbek ilmiy yozuvida to‘g‘ri.
- Kod ichidagi izoh/print matnlaridagi ASCII apostroflar — testlar buzilmasligi uchun tegilmadi.
- `data-sub="Lugʻat"` (U+02BB) — dvigatel/shablon darajasida, dvigatel egasiga yuborildi.
