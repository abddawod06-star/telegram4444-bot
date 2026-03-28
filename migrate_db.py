import sqlite3

try:
    conn = sqlite3.connect('/home/ubuntu/bot_analysis/library.db')
    cursor = conn.cursor()
    
    # إضافة حقل lecture_type لجدول lectures
    try:
        cursor.execute("ALTER TABLE lectures ADD COLUMN lecture_type VARCHAR DEFAULT 'theoretical'")
        print("✅ تم إضافة حقل 'lecture_type' لجدول المحاضرات.")
    except sqlite3.OperationalError:
        print("⚠️ حقل 'lecture_type' موجود بالفعل.")
        
    # تحديث كافة المحاضرات الحالية لتصبح "theoretical"
    cursor.execute("UPDATE lectures SET lecture_type = 'theoretical' WHERE lecture_type IS NULL OR lecture_type = ''")
    print(f"✅ تم تحديث {cursor.rowcount} محاضرة لتصبح في القسم النظري.")
    
    conn.commit()
    conn.close()
    print("🎉 اكتمل تحديث قاعدة البيانات بنجاح.")
except Exception as e:
    print(f"❌ خطأ أثناء تحديث قاعدة البيانات: {e}")
