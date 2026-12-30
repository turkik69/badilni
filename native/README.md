# بادلني — البناء الأصلي (Android وiOS)

## Android وGoogle Play
- المعرف: `com.byyassmin.badilni`، Target API 36 عبر Capacitor 8.6.
- القالب: `native/ci/native-android.yml` — انسخه من واجهة GitHub إلى
  `.github/workflows/native-android.yml` على main (الموصّل لا يكتب
  workflows)، ثم Actions ← Android native build ← Run workflow.
- التشغيل غير الموقّع ينتج APK تجريبيًا ويفحص Target API 36 والأذونات
  والأيقونة واسم «بادلني». التشغيل الموقّع (`signed=true`) ينتج AAB
  لرفعه إلى Play ويحتاج أسرار upload keystore الأربعة (ANDROID_*) في
  GitHub Secrets؛ لا يُحفظ المفتاح في المستودع أبدًا.
- إشعارات FCM الأصلية تحتاج تسجيل تطبيق Android في Firebase وسر
  GOOGLE_SERVICES_JSON_BASE64؛ بدونها تعمل الإشعارات داخل التطبيق فقط.
- حالة نقاط Google Play الـ15 وإجابات Data Safety/Content Rating
  وخطوات تركي المتبقية: `GOOGLE_PLAY_READINESS.md` في جذر المستودع.

## iOS وTestFlight

- المعرف: `com.byyassmin.badilni` (من capacitor.config.json)
- القالب: `native/ci/native-ios.yml`

## التفعيل (مرة واحدة، بالمتصفح فقط)
صلاحية كتابة `.github/workflows` غير متاحة لموصّل GitHub، لذا:
1. افتح https://github.com/turkik69/badilni في المتصفح مسجلًا الدخول.
2. Add file ← Create new file، واسم الملف `.github/workflows/native-ios.yml`
   (كتابة الشرطات المائلة تنشئ المجلدات).
3. الصق محتوى `native/ci/native-ios.yml` كاملًا كما هو، والتزم على `main`
   برسالة مثل `Activate iOS native build workflow`.
4. تبويب Actions ← ‏iOS native build ← ‏Run workflow، واترك
   `signed=false`، ثم Run.
5. انتظر نجاح `build-unsigned` على macos-26 ونزّل أرتيفاكت
   `badilni-ios-simulator-build`. سجل البناء نفسه يطبع للتحقق:
   CFBundleIdentifier، أوصاف الأذونات العربية، وأبعاد الأيقونة وغياب
   الشفافية عنها. إن فشل أي فحص فالبناء يفشل عمدًا بدل شحن نسخة ناقصة.
6. بعد التفعيل، أي دفع إلى main يمس ملفات الويب يشغّل البناء غير
   الموقّع تلقائيًا.

## البناء الموقّع (بعد حساب Apple Developer)
1. أنشئ App ID بالمعرف أعلاه، شهادة توزيع، وملف توفير App Store.
2. احفظ في GitHub Secrets: ‏APPLE_CERTIFICATE_BASE64،
   APPLE_CERTIFICATE_PASSWORD، APPLE_PROVISIONING_PROFILE_BASE64،
   APPLE_TEAM_ID.
3. شغّل workflow بـ `signed=true`؛ ينتج أرتيفاكت `badilni-ios-ipa`
   (أرشيف Release + تصدير IPA بطريقة app-store-connect).
4. ارفع IPA إلى App Store Connect بـ Transporter، وادعُ مختبِرًا
   داخليًا في TestFlight، واختبر على جهاز حقيقي: الإقلاع، الدخول بحساب
   المراجع، نشر غرض بصورة (إذنا الكاميرا والصور بالعربية)، المطابقة،
   المحادثة، الإبلاغ والحظر، تصدير البيانات، وحذف حساب تجريبي.

## ملاحظات
- أوصاف أذونات الكاميرا والصور بالعربية تُحقن وقت البناء في المسارين
  غير الموقّع والموقّع معًا.
- أيقونة 1024 تُولّد وقت البناء من `icon.svg` وتُسطّح على لون العلامة
  البترولي بلا قناة شفافية، وتستبدل كل صور AppIcon حتى لا تبقى أيقونة
  Capacitor الافتراضية. أيقونات الويب 192/512/maskable/apple-touch موجودة.
- إشعارات APNs الأصلية غير مفعّلة بعد؛ تحتاج قدرة Push Notifications
  ومفتاح APNs في مشروع Capacitor بعد التوقيع، واختبارًا على جهاز.
