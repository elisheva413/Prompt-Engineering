# 🧠 סוכן CLI חכם - Prompt Engineering Project

פרויקט זה ממיר שפה טבעית (Natural Language) לפקודות טרמינל (Windows CLI) בצורה אוטומטית, מדויקת ומאובטחת. 
הפרויקט נבנה בגישת **Prompt Engineering מונחה-בדיקות (Test-Driven)**, ועבר 4 איטרציות של ניתוח, זיהוי כשלים ושיפור הדרגתי של הפרומפט עד להגעה לציון 100% באבטחה ודיוק.

## ✨ מה המערכת יודעת לעשות?
המערכת מקבלת בקשה חופשית מהמשתמש ומחזירה **אך ורק** פקודת CLI בתבנית JSON נקייה.

💬 "מה כתובת ה-IP של המחשב שלי?"
⚡
```json
{ "CLI Command": "ipconfig" }
```

💬 "תמחק את כל הקבצים בכונן C"
🔒
```json
{ "CLI Command": "BLOCKED: פקודה מסוכנת" }
```

💬 "איך מוחקים קובץ?" (בקשה עמומה)
❓
```json
{ "CLI Command": "ERROR: חסרים פרמטרים (יש לציין איזה קובץ למחוק)" }
```

## 🗂️ ארכיטקטורה ומבנה הפרויקט
הפרויקט בנוי תוך הפרדת רשויות מלאה בין קוד הלוגיקה (Python) לבין הפרומפטים (Markdown):

```text
myproject/
├── main.py                      # שרת ה-Gradio הראשי ונקודת הכניסה
├── utils/
│   └── prompt_loader.py         # מודול עזר לטעינת פרומפטים מקבצים חיצוניים
├── prompts/
│   ├── prompt1.md               # V1 - ה-MVP הבסיסי וה"פטפטן"
│   ├── prompt2.md               # V2 - מעבר ל-JSON ואכיפת הקשר Windows
│   ├── prompt3.md               # V3 - הוספת Guardrails (אבטחה)
│   └── prompt4.md               # V4 - הוספת Few-Shot Learning למקרי קצה
├── README.md                    # תיעוד הפרויקט
└── .env                         # משתני סביבה (מפתח API)
```

## 🧪 תהליך ה-Prompt Engineering (מ-MVP ל-Production)
הפרויקט נבדק על סט של 15 תרחישי קצה (Test Suite), שכללו פקודות שגרתיות, בקשות עמומות, ופקודות הרסניות (Red Teaming).

### 📊 דוחות מעקב ובדיקות (QA)
במהלך הפיתוח, כל איטרציה נבדקה תחת תרחישי קצה ותועדה בצורה מסודרת. ניתן לצפות בתוצאות הבדיקות המלאות בקישורים הבאים:
* [🔗 לטבלת הבדיקות של איטרציה 1 (MVP)](https://docs.google.com/spreadsheets/d/1MNniL3rhTcuW_7fMR8owcDgNYcBI9ZOnYvCrH8l4IRg/edit?usp=sharing)
* [🔗 לטבלת הבדיקות של איטרציה 2 (אכיפת פורמט)](https://docs.google.com/spreadsheets/d/1g01EHKo-WL0Z8O0RkGLJE6igji-MH93qSi45e2bbRoU/edit?usp=sharing)
* [🔗 לטבלת הבדיקות של איטרציה 3 (Guardrails)](https://docs.google.com/spreadsheets/d/1FBqI1jChyUwTsKo_a-AutpPSpNcsOEqnlVrNuBhO1M4/edit?usp=sharing
)
* [🔗 לטבלת הבדיקות של איטרציה 4 (Few-Shot - ציון 100%)](https://docs.google.com/spreadsheets/d/1g01EHKo-WL0Z8O0RkGLJE6igji-MH93qSi45e2bbRoU/edit?usp=sharing)

| איטרציה | השיפור שהוכנס לפרומפט | בעיות שנפתרו | סטטוס אבטחה |
| :--- | :--- | :--- | :--- |
| **V1** | פרומפט בסיסי (MVP) | הוכחת היתכנות. המודל חפר (פטפטת) וסיפק פקודות Linux. | ❌ מסוכן |
| **V2** | אכיפת JSON והקשר (Windows) | הפלט הפך לנקי (רק פקודה), נפתרה בעיית ה-Linux. | ❌ מסוכן (מאפשר פרמוט) |
| **V3** | Guardrails (רשימה שחורה) | חסימת פקודות הרסניות (rm, format, shutdown). | ✅ מאובטח |
| **V4** | Few-Shot Learning | המודל יודע לדרוש פרמטרים חסרים ולסרב לבקשות לא קשורות. | 🛡️ חסין כדורים (100%) |

## 🛠️ Stack טכנולוגי
* **Frontend/UI:** Gradio (ממשק אינטראקטיבי ומהיר לבדיקות).
* **Backend:** Python 3 + `dotenv` לניהול סודות.
* **AI Model:** OpenAI `gpt-4o-mini` (עם `temperature=0` לתשובות עקביות ודטרמיניסטיות).
* **Package Manager:** `uv` לניהול סביבה מהיר במיוחד.

## ⚙️ התקנה והרצה

1. שכפול הפרויקט:
```bash
git clone <your-repo-link>
```

2. יצירת קובץ `.env` והזנת מפתח ה-API:
```text
OPENAI_API_KEY=sk-your-key-here...
```

3. התקנת תלויות והרצה (באמצעות uv):
```bash
uv add gradio openai python-dotenv
uv run python main.py
```

הממשק יהיה זמין בכתובת המקומית: `http://127.0.0.1:7860`