from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, Date, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import os

Base = declarative_base()

class Skill(Base):
    __tablename__ = 'main_skill'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    score = Column(Integer, default=80)
    name_embedding = Column(Text)
    image = Column(String(100))
    is_key_skill = Column(Boolean, default=False)

class UserProfile(Base):
    __tablename__ = 'main_userprofile'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    avatar = Column(String(100))
    title = Column(String(200))
    bio = Column(Text)
    bio_embedding = Column(Text)
    cv = Column(String(100))

class Portfolio(Base):
    __tablename__ = 'main_portfolio'
    
    id = Column(Integer, primary_key=True)
    date = Column(DateTime)
    name = Column(String(200))
    name_embedding = Column(Text)
    description = Column(String(500))
    description_embedding = Column(Text)
    body = Column(Text)
    body_embedding = Column(Text)
    url = Column(String(200))
    core_skill = Column(String(264), default='PYTHON')
    category = Column(String(264), default='WEB DEVELOPMENT')
    tier = Column(String(1), default='A')
    image_url = Column(String(200))
    star = Column(Boolean, default=False)
    featured = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    slug = Column(String(50))

class MLModel(Base):
    __tablename__ = 'main_mlmodel'
    
    id = Column(Integer, primary_key=True)
    date = Column(DateTime)
    name = Column(String(200))
    name_embedding = Column(Text)
    body = Column(Text)
    body_embedding = Column(Text)
    category = Column(String(264), default='SUPERVISED_LEARNING')
    tier = Column(String(1), default='A')
    image = Column(String(100))
    github_url = Column(String(200))
    slug = Column(String(50))
    is_active = Column(Boolean, default=True)

class Project(Base):
    __tablename__ = 'main_project'
    
    id = Column(Integer, primary_key=True)
    date = Column(Date)
    name = Column(String(264))
    name_embedding = Column(Text)
    status = Column(String(1000), default='Just Started')
    slug = Column(String(50))
    core_skill = Column(String(264), default='PYTHON')
    category = Column(String(264), default='WEB DEVELOPMENT')
    url = Column(String(200))
    description = Column(Text)
    description_embedding = Column(Text)
    body = Column(Text)
    body_embedding = Column(Text)
    for_sale = Column(Boolean, default=False)

class Blog(Base):
    __tablename__ = 'main_blog'
    
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime)
    author = Column(String(200))
    name = Column(String(200))
    name_embedding = Column(Text)
    description = Column(String(500))
    description_embedding = Column(Text)
    body = Column(Text)
    body_embedding = Column(Text)
    category = Column(String(264), default='WEB DEVELOPMENT')
    slug = Column(String(50))
    is_active = Column(Boolean, default=True)

class Certificate(Base):
    __tablename__ = 'main_certificate'
    
    id = Column(Integer, primary_key=True)
    date = Column(DateTime)
    name = Column(String(100))
    name_embedding = Column(Text)
    title = Column(String(200))
    title_embedding = Column(Text)
    description = Column(String(500))
    description_embedding = Column(Text)
    is_active = Column(Boolean, default=True)
    url = Column(String(200))

class Award(Base):
    __tablename__ = 'main_award'
    
    id = Column(Integer, primary_key=True)
    date = Column(DateTime)
    issued_by = Column(String(100))
    title = Column(String(200))
    title_embedding = Column(Text)
    description = Column(String(500))
    description_embedding = Column(Text)
    is_active = Column(Boolean, default=True)

class JobExperience(Base):
    __tablename__ = 'main_jobexperience'
    
    id = Column(Integer, primary_key=True)
    job_title = Column(String(100))
    job_title_embedding = Column(Text)
    company_name = Column(String(100))
    company_name_embedding = Column(Text)
    location = Column(String(100))
    location_embedding = Column(Text)
    start_date = Column(Date)
    end_date = Column(Date)
    description = Column(Text)
    description_embedding = Column(Text)
    is_current = Column(Boolean, default=False)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    url = Column(String(200))

# Database setup
def get_db_session():
    db_path = os.path.join(os.path.dirname(__file__), 'db.sqlite3')
    engine = create_engine(f'sqlite:///{db_path}')
    Session = sessionmaker(bind=engine)
    return Session()