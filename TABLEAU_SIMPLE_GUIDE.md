# 📊 دليل نشر المشروع على Tableau Public - خطوات مبسطة

## 🎯 الهدف
نشر 3 لوحات تفاعلية احترافية على حسابك في Tableau Public في أقل من 30 دقيقة!

---

## 📥 الخطوة 1: فتح Tableau Desktop

1. افتح برنامج **Tableau Desktop** أو **Tableau Public** الذي قمت بتنزيله
2. إذا طلب منك تسجيل الدخول، استخدم:
   - Email: `sedeegalkhidir@gmail.com`
   - Password: `SEDeeg@0999`

---

## 📊 الخطوة 2: إنشاء اللوحة الأولى - السوق غير الرسمي

### 2.1 ربط البيانات
1. في Tableau، اضغط على **"Text file"** أو **"Connect to Data"**
2. تصفح إلى المجلد: `github_repo/tableau_data/`
3. اختر ملف: `informal_market.csv`
4. اضغط **Open**

### 2.2 إنشاء الرسوم البيانية

#### الرسم الأول: توزيع التجار حسب القطاع (Pie Chart)
1. اسحب `Sector` إلى **Color**
2. اسحب `Trader_ID` إلى **Size** (غيره إلى Count)
3. غير نوع الرسم إلى **Pie**
4. أضف Labels
5. اسم الورقة: "Sector Distribution"

#### الرسم الثاني: التوزيع الجغرافي (Bar Chart)
1. ورقة جديدة (New Worksheet)
2. اسحب `Location` إلى **Rows**
3. اسحب `Trader_ID` إلى **Columns** (Count)
4. رتب تنازلياً
5. اسم الورقة: "Geographic Distribution"

#### الرسم الثالث: المخاطر vs الحجم (Scatter Plot)
1. ورقة جديدة
2. اسحب `Daily_Volume` إلى **Columns**
3. اسحب `Risk_Index` إلى **Rows**
4. اسحب `Sector` إلى **Color**
5. أضف خط الاتجاه من قائمة Analytics
6. اسم الورقة: "Risk vs Volume"

### 2.3 إنشاء Dashboard
1. اضغط على **New Dashboard** في الأسفل
2. اسحب الأوراق الثلاث إلى Dashboard
3. رتبهم بشكل جميل
4. أضف عنوان: "Sudan Informal Market Analysis"
5. أضف فلاتر للـ Sector و Location

### 2.4 النشر
1. اذهب إلى **File** → **Save to Tableau Public As...**
2. سجل دخول إذا طُلب منك
3. اسم الملف: "Sudan-Informal-Market-Dashboard"
4. اضغط **Save**
5. سيتم رفعه تلقائياً!

---

## 💰 الخطوة 3: إنشاء اللوحة الثانية - التمويل الأصغر

### 3.1 ربط البيانات الجديدة
1. في نفس Tableau، اضغط **Data** → **New Data Source**
2. اختر `womens_microfinance.csv`

### 3.2 إنشاء الرسوم البيانية

#### الرسم الأول: أداء القروض حسب نوع المشروع
1. ورقة جديدة
2. اسحب `Project_Type` إلى **Rows**
3. اسحب `Repayment_Rate` إلى **Columns** (Average)
4. اسم الورقة: "Loan Performance"

#### الرسم الثاني: الوظائف المُنشأة
1. ورقة جديدة
2. اسحب `Project_Type` إلى **Color**
3. اسحب `Job_Created` إلى **Size** (Sum)
4. غير إلى **Circle**
5. اسم الورقة: "Job Creation"

#### الرسم الثالث: توزيع مبالغ القروض
1. ورقة جديدة
2. اسحب `Loan_Amount` إلى **Columns**
3. اضغط بالزر الأيمن → **Create Bins** (حجم: 500)
4. اسحب `Loan_ID` إلى **Rows** (Count)
5. اسم الورقة: "Loan Distribution"

### 3.3 إنشاء Dashboard
1. **New Dashboard**
2. اسحب الأوراق الثلاث
3. عنوان: "Women's Microfinance Impact"
4. أضف فلتر للـ Project_Type

### 3.4 النشر
1. **File** → **Save to Tableau Public As...**
2. اسم: "Sudan-Microfinance-Dashboard"
3. **Save**

---

## 📈 الخطوة 4: إنشاء اللوحة الثالثة - مخاطر السيولة

### 4.1 ربط البيانات
1. **Data** → **New Data Source**
2. اختر `liquidity_risk.csv`
3. تأكد أن `Date` معرّف كـ **Date**

### 4.2 إنشاء الرسوم البيانية

#### الرسم الأول: اتجاهات سعر الصرف (Line Chart)
1. ورقة جديدة
2. اسحب `Date` إلى **Columns** (Continuous, Month)
3. اسحب `Parallel_Rate` إلى **Rows**
4. اسحب `Official_Rate` إلى **Rows** (نفس المحور)
5. اضغط بالزر الأيمن على المحور الأيمن → **Dual Axis**
6. **Synchronize Axis**
7. لون `Parallel_Rate` أحمر، `Official_Rate` أزرق
8. اسم الورقة: "Exchange Rate Trends"

#### الرسم الثاني: تأثير تدخل البنك المركزي
1. ورقة جديدة
2. اسحب `CBOS_Intervention` إلى **Columns**
3. اسحب `Spread` إلى **Rows**
4. اسم الورقة: "Intervention Impact"

#### الرسم الثالث: اتجاه التضخم (Area Chart)
1. ورقة جديدة
2. اسحب `Date` إلى **Columns** (Month)
3. اسحب `Inflation` إلى **Rows**
4. غير إلى **Area**
5. اسم الورقة: "Inflation Trend"

### 4.3 إنشاء Dashboard
1. **New Dashboard**
2. اسحب الأوراق الثلاث
3. عنوان: "Sudan Liquidity Risk Dashboard"
4. أضف فلتر للتاريخ

### 4.4 النشر
1. **File** → **Save to Tableau Public As...**
2. اسم: "Sudan-Liquidity-Risk-Dashboard"
3. **Save**

---

## ✅ الخطوة 5: الحصول على الروابط

### 5.1 زيارة ملفك الشخصي
1. اذهب إلى: https://public.tableau.com/app/profile/sedeegsudan
2. ستجد اللوحات الثلاث منشورة

### 5.2 نسخ الروابط
1. اضغط على كل لوحة
2. اضغط **Share**
3. انسخ الرابط

### 5.3 إضافة الروابط إلى GitHub
1. افتح GitHub: https://github.com/Sedeegsudan/sudan-finance-portfolio-analysis
2. اضغط على ملف **README.md**
3. اضغط **Edit** (أيقونة القلم)
4. أضف قسم جديد:

```markdown
## 📊 Interactive Tableau Dashboards

Explore live interactive visualizations:

1. **[Informal Market Dashboard](YOUR_LINK_1)**
   - Sector distribution and geographic analysis
   - Risk assessment and trading patterns
   
2. **[Women's Microfinance Dashboard](YOUR_LINK_2)**
   - Loan performance and repayment rates
   - Job creation and social impact
   
3. **[Liquidity Risk Dashboard](YOUR_LINK_3)**
   - Exchange rate trends and volatility
   - Central bank intervention analysis
```

5. استبدل `YOUR_LINK_1`, `YOUR_LINK_2`, `YOUR_LINK_3` بالروابط الحقيقية
6. اضغط **Commit changes**

---

## 🎨 نصائح للتنسيق الاحترافي

### الألوان
استخدم نفس الألوان في كل اللوحات:
- **أزرق**: #1f77b4
- **برتقالي**: #ff7f0e
- **أخضر**: #2ca02c
- **أحمر**: #d62728

### العناوين
- عنوان Dashboard: 24pt, Bold
- عنوان الرسم: 14pt, Medium
- Labels: 10pt

### التخطيط
- اترك مسافات بين الرسوم
- رتب الرسوم بشكل متناسق
- استخدم Containers للتنظيم

---

## 🆘 حل المشاكل

### المشكلة: البيانات لا تظهر
**الحل**: تأكد أن ملف CSV بترميز UTF-8

### المشكلة: التاريخ لا يُعرف بشكل صحيح
**الحل**: 
1. اضغط على `Date` في Data pane
2. اختر **Change Data Type** → **Date**

### المشكلة: الرسم لا يظهر كما متوقع
**الحل**: تأكد أنك تستخدم الـ Aggregation الصحيح (Sum, Average, Count)

### المشكلة: لا أستطيع النشر
**الحل**: 
1. تأكد أنك مسجل دخول في Tableau Public
2. تأكد من اتصال الإنترنت
3. حاول **File** → **Save to Tableau Public As...**

---

## ⏱️ الوقت المتوقع

- **اللوحة الأولى**: 15 دقيقة
- **اللوحة الثانية**: 10 دقائق
- **اللوحة الثالثة**: 10 دقائق
- **إضافة الروابط لـ GitHub**: 5 دقائق

**المجموع**: 40 دقيقة تقريباً

---

## 🎯 النتيجة النهائية

بعد إتمام هذه الخطوات، سيكون لديك:

✅ 3 لوحات تفاعلية احترافية على Tableau Public
✅ روابط مباشرة للوحات في GitHub README
✅ مشروع Portfolio كامل يعرض مهاراتك
✅ إثبات عملي لقدراتك في تحليل البيانات

---

## 📸 لقطات شاشة مفيدة

### كيف تبدو اللوحة النهائية:
- **أعلى**: رسمان جنباً إلى جنب
- **وسط**: رسم كبير بعرض كامل
- **أسفل**: رسمان جنباً إلى جنب
- **جانب**: فلاتر تفاعلية

---

## 💡 نصيحة أخيرة

**لا تقلق من الكمال في المرة الأولى!**

- يمكنك دائماً تعديل اللوحات بعد النشر
- جرب ألوان وتخطيطات مختلفة
- اطلب رأي الأصدقاء والزملاء
- تعلم من أمثلة Tableau Public Gallery

---

## 🚀 ابدأ الآن!

**الخطوة التالية**: افتح Tableau Desktop واتبع الخطوات أعلاه!

**ملفات CSV جاهزة في**: `github_repo/tableau_data/`

**حظاً موفقاً!** 🎉📊

---

## 📞 مصادر إضافية

- **Tableau Public Gallery**: https://public.tableau.com/app/discover
- **Tableau Tutorials**: https://public.tableau.com/en-us/s/resources
- **YouTube**: ابحث عن "Tableau Public Tutorial for Beginners"

---

**ملاحظة**: إذا واجهت أي صعوبة، يمكنك دائماً الرجوع إلى ملف `TABLEAU_WORKBOOK_GUIDE.md` للحصول على تفاصيل أكثر شمولاً.
