# ZENTRIX — Aksu Studio

GitHub deposunun köküne bu klasörün içeriğini yükleyin. Gizli .github klasörünü unutmayın. Actions > ZENTRIX Android > Run workflow. Çıktıda test APK ve imzasız release AAB bulunur. Play Console için kalıcı upload key ile imzalama ayrıca kurulmalıdır. Sürüm kodunu yayın öncesi kontrol edin.

Oyun www/index.html içinde, orijinal V46 korunmuştur. Android Firebase yapılandırması build sırasında android/app altına kopyalanır. iOS için orijinal GoogleService-Info.plist eksik; Firebase'den indirin ve Xcode projesine ekleyin. iOS build bu pakette yoktur.

Mevcut Google giriş kodu web popup kullanır. HTTPS web yayını ve yetkili domain gerekir. Android/iOS WebView içinde native Google giriş entegrasyonu henüz yapılmadı. Android SHA-1/SHA-256 ekleyip güncel google-services.json indirin. Apple giriş arayüzü/entegrasyonu yoktur.

Firestore kuralları sadece giriş yapmış kullanıcıların leaderboard okumasına izin verir; istemciden puan yazmayı engeller. Kuralları yayınlamadan önce mevcut kuralları inceleyin. Güvenilir puan doğrulama sunucusu henüz yoktur. Reklam ve satın alma köprüleri yapılandırılmamıştır; gerçek reklam veya ödeme çalışması beklenmemelidir. Özel ikon sağlanmadığı için Capacitor varsayılan ikonları kullanılır.

Firebase web SDK CDN üzerinden yüklenir. İnternet gerekir. Build ve cihaz testi bu ortamda yapılmadı.
