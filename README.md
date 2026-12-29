Last updated: 2026-12-04

# مكتبة trustme للغة APL

مكتبة trustme للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trustme`.

## التثبيت

```
عمار مكتبة تحميل trustme
```

أو من داخل مشروعك:

```apl
استورد trustme
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trustme`، فلازم تكون متسطبة:

```
pip install trustme
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 14، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تروستم_CA` | `trustme.CA` | دالة |
| `تروستم_CA_إنشاء_تشيلد_كا` | `trustme.CA.create_child_ca` | دالة |
| `تروستم_CA_فروم_بيم` | `trustme.CA.from_pem` | دالة |
| `تروستم_CA_كونفيجور_تروست` | `trustme.CA.configure_trust` | دالة |
| `تروستم_CA_يسوي_سيرت` | `trustme.CA.issue_cert` | دالة |
| `تروستم_CA_يسوي_سيرفير_سيرت` | `trustme.CA.issue_server_cert` | دالة |
| `تروستم_بلوب` | `trustme.Blob` | دالة |
| `تروستم_بلوب_اكتب_إلى_مسار` | `trustme.Blob.write_to_path` | دالة |
| `تروستم_بلوب_بايتات` | `trustme.Blob.bytes` | دالة |
| `تروستم_بلوب_تيمبفيل` | `trustme.Blob.tempfile` | دالة |
| `تروستم_عشوائي_نص` | `trustme.random_text` | دالة |
| `تروستم_ليف_سيرت` | `trustme.LeafCert` | دالة |
| `تروستم_ليف_سيرت_كونفيجور_سيرت` | `trustme.LeafCert.configure_cert` | دالة |
| `تروستم_مفتاح_نوع` | `trustme.KeyType` | دالة |
| `تروستم_TYPE_تشيكينج` | `trustme.TYPE_CHECKING` | ثابت |
