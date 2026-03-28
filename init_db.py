from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Year, Subject, User, Setting

DATABASE_URL = "sqlite:///library.db"
OWNER_ID = 8465734371

def init_db():
    engine = create_engine(DATABASE_URL)
    # تحديث الجداول مع الحفاظ على البيانات الموجودة
    Base.metadata.create_all(engine)
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # إضافة السنوات الدراسية إذا لم تكن موجودة
    years_names = ["السنة الأولى", "السنة الثانية", "السنة الثالثة", "السنة الرابعة"]
    for name in years_names:
        if not session.query(Year).filter_by(name=name).first():
            year = Year(name=name)
            session.add(year)
    session.commit()
    
    # إضافة المالك إذا لم يكن موجوداً
    if not session.query(User).filter_by(telegram_id=OWNER_ID).first():
        owner = User(
            telegram_id=OWNER_ID,
            username="Owner",
            full_name="المالك الأساسي",
            is_admin=True,
            is_owner=True,
            can_add_subject=True,
            can_delete_subject=True,
            can_add_lecture=True,
            can_delete_lecture=True,
            can_send_broadcast=True
        )
        session.add(owner)
    
    # إضافة رقم الواتساب الافتراضي
    if not session.query(Setting).filter_by(key="whatsapp_number").first():
        whatsapp = Setting(key="whatsapp_number", value="00963947230567")
        session.add(whatsapp)
    
    session.commit()
    session.close()
    print("✅ تم تحديث قاعدة البيانات وإضافة رقم الواتساب الافتراضي.")

if __name__ == "__main__":
    init_db()
