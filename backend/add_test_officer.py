import sys, os
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.append(project_root)
from app.core.database import SessionLocal, Base, engine
from app.core.security import hash_password
from app.models.user import Officer
Base.metadata.create_all(bind=engine)
badge_number='TG1001'
full_name='Test Officer'
password='test'
db=SessionLocal()
if db.query(Officer).filter(Officer.badge_number==badge_number).first():
    print('Officer already exists')
else:
    officer=Officer(badge_number=badge_number,full_name=full_name,hashed_password=hash_password(password),role='officer',rank='Constable',is_verified=True,station='Test Station',district='Test District')
    db.add(officer)
    db.commit()
    print('Test officer created')
    
