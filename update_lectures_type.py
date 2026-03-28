from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Lecture

DATABASE_URL = "sqlite:///library.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

try:
    # تحديث كافة المحاضرات التي ليس لها نوع أو نوعها غير صحيح لتصبح "theoretical"
    lectures = session.query(Lecture).all()
    count = 0
    for lec in lectures:
        if not hasattr(lec, 'lecture_type') or lec.lecture_type is None or lec.lecture_type == "":
            lec.lecture_type = "theoretical"
            count += 1
    
    session.commit()
    print(f"✅ تم تحديث {count} محاضرة لتصبح في القسم النظري.")
except Exception as e:
    print(f"❌ خطأ أثناء التحديث: {e}")
finally:
    session.close()
