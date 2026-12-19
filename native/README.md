# بادلني — بناء iOS وTestFlight

- المعرف: `com.byyassmin.badilni` (من capacitor.config.json)
- القالب: `native/ci/native-ios.yml` — يُنسخ إلى `.github/workflows/native-ios.yml` من واجهة GitHub (صلاحية workflows لا تُكتب بالموصّل)، ثم يُشغَّل يدويًا signed=false للتحقق من البناء غير الموقّع على macos-26.
- للبناء الموقّع بعد حساب Apple Developer: أنشئ App ID بالمعرف أعلاه، شهادة توزيع، وملف توفير App Store، واحفظها في GitHub Secrets بالأسماء: APPLE_CERTIFICATE_BASE64، APPLE_CERTIFICATE_PASSWORD، APPLE_PROVISIONING_PROFILE_BASE64، APPLE_TEAM_ID. ثم شغّل workflow بـ signed=true.
- ارفع الأرشيف/IPA إلى App Store Connect بـ Transporter أو Xcode، وادعُ مختبِرًا داخليًا في TestFlight.
- أوصاف أذونات الكاميرا والصور بالعربية تُحقن وقت البناء في القالب.
- الأيقونات: icon-192/512/maskable/apple-touch موجودة؛ أيقونة متجر 1024 تُولّد من icon.svg بسكربت scripts/generate-icons.py.
