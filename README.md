# DarkPsychologyyy

Her videoda bir zihin oyununu kesip içini gösteren, tamamen otomatik bir YouTube stüdyosu: manipülasyon, dolandırıcılık, ünlü deneyler, gerçek vakalar. Bütün çizimler, ses ve müzik bu depodaki kodla GitHub'ın kendi makinesinde üretilir. Video başına ücretli hiçbir servis çağrılmaz.

| Yayın | Ne zaman (Türkiye, kış) | Nereden | İş akışı |
| --- | --- | --- | --- |
| Shorts | Her gün 16:00 ve 03:00 | `shorts/queue.json` | [daily_shorts.yml](.github/workflows/daily_shorts.yml) |
| Uzun video | 3 günde bir 22:00 | `films/queue.json` | [long-film.yml](.github/workflows/long-film.yml) |

New York yaz saatine geçince Türkiye saatleri bir saat erkene gelir. GitHub saatinde başlamayabilir. Bu yüzden her yayın için gün içinde birkaç kontrol vardır. Erken biten video YouTube'a gizli yüklenir ve saatinde YouTube tarafından açılır.

## Nasıl çalışır

1. Sıradaki bölüm seçilir. Daha önce yayınlanan ya da kanalda aynı başlıkla duran hiçbir bölüm seçilmez.
2. Metin yerel sesle okunur ve her satır geri dinlenip kontrol edilir.
3. Görüntü, müzik, efekt ve kapak çizilir.
4. Süre, ses seviyesi, donuk ya da boş görüntü ve kapak kontrol edilir. Biri bile geçmezse yayın olmaz.
5. Yayın kaydı ayrılır, video bir kez yüklenir, kapak eklenir. Kayıtlar `.github/darkpsychologyyy_uploads.json` ve `records/` içinde durur.

## Tekrar yok

Her konu bir kez anlatılır. Her videonun açtığı nesne, mekânı, müziği, ilk cümlesi ve sonu farklıdır, arka arkaya iki video aynı türden olamaz. Bunu [testler](tests/test_stock.py) denetler, kurallar [GUIDE.md](GUIDE.md) içindedir.

## Stok

`python stock.py` rafta kaç günlük bölüm olduğunu gösterir. Raf azaldığında Claude'daki zamanlanmış görevler yeni bölümleri hazırlar, [check-episodes.yml](.github/workflows/check-episodes.yml) onları baştan sona üretip dener. Bu iş akışı yayın yapamaz.

## Gerekenler

GitHub'da **Settings → Secrets and variables → Actions**:

- Secrets: `YOUTUBE_CHANNEL_ID`, `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`
- Variables: `AUTO_PUBLISH=true` (Shorts yayınını açar)

`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ve `FISH_API_KEY` artık kullanılmaz.

## Bir şey ters giderse

Önce Actions özetine ve YouTube Studio'daki son videolara bakın. Video Studio'da duruyorsa yeniden yüklemeyin. Kayıtta `pending` ya da `reserved` yazan bir video yüklenmiş olabilir, önce Studio'yu kontrol edin. Yayın geçmişini silmeyin.

## Eski sistem

`generate_script.py`, `generate_short.py`, `voice_engine.py`, `animation_engine.py` ve bunlara ait dosyalar önceki çöp adam hikâyelerinden kaldı. Yayında kullanılmıyorlar, geri dönmek gerekirse diye duruyorlar.
