# 📋 Tableau Quick Reference Card - مرجع سريع

## 🎯 الخطوات الأساسية (5 دقائق)

### 1. فتح Tableau
```
افتح Tableau Desktop → Connect to Data → Text file
```

### 2. اختيار الملف
```
تصفح إلى: github_repo/tableau_data/
اختر: informal_market.csv (أو أي ملف آخر)
```

### 3. إنشاء رسم بياني
```
- اسحب الحقول من Data pane إلى Rows/Columns
- غير نوع الرسم من Marks card
- أضف Colors و Labels
```

### 4. إنشاء Dashboard
```
New Dashboard → اسحب الأوراق → رتبها → أضف عنوان
```

### 5. النشر
```
File → Save to Tableau Public As... → سجل دخول → Save
```

---

## 🎨 أنواع الرسوم البيانية الشائعة

| النوع | متى تستخدمه | كيف |
|-------|-------------|-----|
| **Bar Chart** | مقارنة القيم | Dimension → Rows, Measure → Columns |
| **Pie Chart** | النسب المئوية | Dimension → Color, Measure → Size, Mark: Pie |
| **Line Chart** | الاتجاهات الزمنية | Date → Columns, Measure → Rows |
| **Scatter Plot** | العلاقات | Measure → Columns, Measure → Rows |
| **Area Chart** | الاتجاهات مع الحجم | Date → Columns, Measure → Rows, Mark: Area |

---

## 🔧 العمليات الأساسية

### تغيير نوع التجميع (Aggregation)
```
اضغط بالزر الأيمن على الحقل → Measure → Sum/Average/Count
```

### إضافة فلتر
```
اسحب الحقل إلى Filters → اختر القيم → Show Filter
```

### إضافة خط اتجاه
```
Analytics pane → اسحب Trend Line إلى الرسم
```

### تغيير الألوان
```
اضغط على Color في Marks → Edit Colors → اختر اللون
```

### إضافة Labels
```
اسحب الحقل إلى Label في Marks card
```

---

## 📊 الملفات الثلاثة وما تحتويه

### 1. informal_market.csv (10,000 سجل)
**الحقول**:
- `Trader_ID`: معرف التاجر
- `Location`: المنطقة (Bahri, Omdurman, Khartoum, North, South)
- `Sector`: القطاع (Agriculture, Trade, Services, Handicrafts, Transportation)
- `Daily_Volume`: حجم التداول اليومي (USD)
- `Risk_Index`: مؤشر المخاطرة (1-10)
- `Currency_Type`: نوع العملة (USD, SDG, Mixed)
- `Is_Registered`: مسجل رسمياً؟ (Yes/No)

**رسوم مقترحة**:
- Pie: Sector distribution
- Bar: Location distribution
- Scatter: Risk_Index vs Daily_Volume

---

### 2. womens_microfinance.csv (600 سجل)
**الحقول**:
- `Loan_ID`: معرف القرض
- `Borrower_ID`: معرف المقترضة
- `Project_Type`: نوع المشروع (Agriculture, Trade, Services, Handicrafts)
- `Loan_Amount`: مبلغ القرض (USD)
- `Repayment_Rate`: معدل السداد (%)
- `Job_Created`: عدد الوظائف المُنشأة
- `Impact_Score`: درجة التأثير الاجتماعي (60-98)

**رسوم مقترحة**:
- Bar: Repayment_Rate by Project_Type
- Bubble: Job_Created by Project_Type
- Histogram: Loan_Amount distribution

---

### 3. liquidity_risk.csv (1,825 سجل)
**الحقول**:
- `Date`: التاريخ
- `Parallel_Rate`: سعر الصرف الموازي (SDG/USD)
- `Official_Rate`: سعر الصرف الرسمي (SDG/USD)
- `Inflation`: معدل التضخم (%)
- `USD_Liquidity`: سيولة الدولار (مليون)
- `CBOS_Intervention`: تدخل البنك المركزي (Yes/No)
- `Spread`: الفارق بين السعرين (%)

**رسوم مقترحة**:
- Dual-axis Line: Parallel_Rate vs Official_Rate over time
- Box Plot: Spread by CBOS_Intervention
- Area: Inflation trend

---

## ⌨️ اختصارات لوحة المفاتيح

| الاختصار | الوظيفة |
|---------|---------|
| `Ctrl + M` | ورقة جديدة (New Worksheet) |
| `Ctrl + D` | لوحة جديدة (New Dashboard) |
| `Ctrl + S` | حفظ |
| `Ctrl + Z` | تراجع |
| `Ctrl + Y` | إعادة |
| `F7` | عرض البيانات |
| `Ctrl + W` | إغلاق الورقة |

---

## 🎯 قائمة التحقق السريعة

قبل النشر، تأكد من:
- [ ] جميع الرسوم لها عناوين واضحة
- [ ] الألوان متناسقة
- [ ] الفلاتر تعمل بشكل صحيح
- [ ] Labels مقروءة
- [ ] Dashboard منظم وجميل
- [ ] لا توجد أخطاء في البيانات

---

## 🔗 الروابط المهمة

- **ملفك الشخصي**: https://public.tableau.com/app/profile/sedeegsudan
- **GitHub**: https://github.com/Sedeegsudan/sudan-finance-portfolio-analysis
- **ملفات CSV**: `github_repo/tableau_data/`

---

## 💡 نصائح سريعة

1. **ابدأ بسيط**: لا تحاول إنشاء كل شيء دفعة واحدة
2. **استخدم Show Me**: يقترح أفضل نوع رسم بياني
3. **جرب الألوان**: استخدم Color Legends
4. **أضف Tooltips**: معلومات إضافية عند التمرير
5. **استخدم Filters**: اجعل اللوحة تفاعلية

---

## 🆘 حلول سريعة

| المشكلة | الحل |
|---------|------|
| البيانات لا تظهر | تحقق من نوع البيانات (Data Type) |
| الرسم فارغ | تأكد من استخدام Aggregation صحيح |
| التاريخ لا يعمل | غير نوع الحقل إلى Date |
| لا أستطيع النشر | تأكد من تسجيل الدخول |
| الألوان غير واضحة | استخدم Edit Colors |

---

## 📞 الدعم

- **Tableau Community**: https://community.tableau.com/
- **YouTube**: "Tableau Public Tutorial"
- **الدليل الشامل**: `TABLEAU_WORKBOOK_GUIDE.md`
- **الدليل المبسط**: `TABLEAU_SIMPLE_GUIDE.md`

---

## ⏱️ جدول زمني

| المهمة | الوقت |
|--------|-------|
| ربط البيانات | 2 دقيقة |
| إنشاء 3 رسوم | 10 دقائق |
| إنشاء Dashboard | 3 دقائق |
| النشر | 2 دقيقة |
| **المجموع** | **17 دقيقة/لوحة** |

---

## ✅ الخطوات التالية

1. افتح Tableau Desktop
2. افتح `TABLEAU_SIMPLE_GUIDE.md`
3. اتبع الخطوات خطوة بخطوة
4. انشر اللوحات
5. أضف الروابط إلى GitHub

---

**حظاً موفقاً!** 🚀📊

**ملاحظة**: هذا مرجع سريع. للتفاصيل الكاملة، راجع `TABLEAU_SIMPLE_GUIDE.md` أو `TABLEAU_WORKBOOK_GUIDE.md`.
