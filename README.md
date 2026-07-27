# MedAI

مشروع MedAI — هيكل مبدئي لتطبيق يستخدم LLM وRAG لإدارة قاعدة معرفية.

الهيكل:
- app/: كود التطبيق
  - api/
  - rag/
  - llm/
  - ui/
  - services/
  - utils/
- knowledge_base/
  - pdfs/
  - vector_db/
- tests/

لتشغيل تجريبي:
1. إنشاء بيئة افتراضية.
2. تثبيت المتطلبات: `pip install -r requirements.txt`
3. تشغيل: `python app.py`
