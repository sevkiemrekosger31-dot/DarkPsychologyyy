# DarkPsychologyyy

Psikoloji videoları için V7 sahnelerini hazırlar. Kamera, hareket ve ses kontrollerinden sonra yayın kaydı oluşturur. YouTube yüklemesi onaylanınca konu geçmişini günceller.

## Otomatik yayın

Aktif iş akışı [`daily_shorts.yml`](.github/workflows/daily_shorts.yml). Zamanlar kontrol ve başlangıç hedefleridir. GitHub gecikmesi ve işleme süresi yayını geciktirebilir.

Günde iki yayın penceresi var. New York yaz saatine geçtiğinde Türkiye karşılıkları bir saat erkene gelir. +1 ertesi günü gösterir.

| New York saati | UTC | Türkiye |
| --- | --- | --- |
| 08:00 kış | 13:00 | 16:00 |
| 19:00 kış | 00:00 +1 | 03:00 +1 |
| 08:00 yaz | 12:00 | 15:00 |
| 19:00 yaz | 23:00 | 02:00 +1 |

GitHub, New York saatiyle 02:37, 05:17, 08:17, 13:17, 16:17, 19:17 zamanlarında kontrol başlatır. Erken tamamlanan video gizli yüklenir ve YouTube üzerinde hedef saate planlanır. Geç kalan iş yalnızca aynı yayın aralığı içinde paylaşabilir. Telafide ve ilk taslak uygun olmadığında, konu geçmişinde bulunmayan ve aynı denetimlerden geçen yerel bir hikâye seçilir. Yedek kalmadıysa ses ve görsel harcaması yapılmaz. Her kontrol yeni video üretme veya yayımlama izni vermez.

## Kurulum

Python 3.11, Node.js 22, FFmpeg, librsvg, Cairo ve g++ gerekir. Ayrıntılı kurulum adımları iş akışında bulunur. GitHub’da **Settings → Secrets and variables → Actions** altında aşağıdaki adları kullanın.

- Secrets — `ANTHROPIC_API_KEY`, `FISH_API_KEY`, `OPENAI_API_KEY`, `YOUTUBE_CHANNEL_ID`, `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`
- Variables — `AUTO_PUBLISH`, `FISH_VOICE_ID`

Otomatik yayın için `AUTO_PUBLISH=true` gerekir. Yapılandırma denetimi yalnızca anahtarların tanımlı olup olmadığına bakar. Model kontrolü yalnızca OpenAI anahtarını, üretim adımı içerik servislerinin anahtarlarını, yükleyici yalnızca YouTube bilgilerini alır. Eski Blender ve hareket testleri üretimden ayrı tutulur.

## Yerel kontrol

Ayrı bir Python ortamında proje kökünden çalıştırın. Testler yayın yapmaz. Canlı iş akışını deneme amacıyla başlatmayın.

```sh
python -m pip install -r requirements.txt
python -m unittest -v test_location_backgrounds test_direct test_workflow test_script_reserve test_clock test_openings test_voice
```

## Seslendirme ve yeniden deneme

Kanal yalnızca `s3-pro-free` ile ses isteği gönderir. Fish Audio bir parametreyi reddederse aynı anlatıcı ve aynı sözlerle sade bir istek dener. Geçici hatalarda sahne başına en fazla üç istek gönderir. Günlüklere hata sınıfı ve durum kodu yazılır. Servisin yanıt metni ve anahtarlar yazılmaz.

Ses hizmeti kullanılamazsa [Kokoro](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1) bütün bölümü yerel olarak tek sesle okur. Bu durumda anlatıcı değişebilir. Yerel işlem için Linux, Python 3.11, venv, curl ve ilk indirmeler için ağ erişimi gerekir. Geçici ortamda çalışan seslendiriciye üretim anahtarları verilmez. İçerik veya izin engelinde işlem durur. Ses doğrulanmadan arka plan üretimi başlamaz.

Başarısız zamanlanmış bir çalışmanın doğrulanmış senaryosu aynı çalışmanın yeniden denemesi için `.github/recovery/<run_id>.json` yolunda bulunuyorsa tekrar kullanılır. Bu dosyada yalnızca paylaşılabilir senaryo yer almalıdır. Kaydın çalışma numarası, senaryo ve konu geçmişi kontrol edilir. Yükleme kaydı veya bekleyen rezervasyonu olan yayınlar yeniden işlenmez.

## Hata durumunda

Önce Actions özetini ve YouTube Studio’daki son videoları kontrol edin. `.github/darkpsychologyyy_uploads.json` içindeki zaman kaydını `output/upload_result.json` ve Studio ile karşılaştırın. Onaylanmamış kayıt dururken üretimi tekrarlamayın.

Sürüm geri alınacaksa ilgili kod değişikliğini ayrı bir PR ile geri alın. Yayın geçmişini ve sonradan eklenen kayıtları koruyun.
