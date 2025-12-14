from sqlalchemy import create_engine
import os

#
# JWT_SECRET=ngay_hom!nay$la%mot^ngay&tuyet*voi
# DB_PASSWORD=0302
# DB_NAME=smarthome_db
# DB_IP=172.17.240.1
# DB_USER=smarthome_user

# GOOGLE_CLIENT_ID=660640329301-7lkjujbdiuag55g7cnj54arp6dpo7qua.apps.googleusercontent.com

# NODE_ENV=development
#

DB_USER = os.getenv("DB_USER", "smarthome_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "0302")
DB_HOST = os.getenv("DB_HOST", "172.17.240.1")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "smarthome_db")

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    "?charset=utf8mb4"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,       # keep connections alive
    pool_recycle=3600,        # recycle connections every hour
    pool_size=10,             # optional: connection pool size
    max_overflow=20,          # optional: extra temporary connections
    echo=False,               # show SQL queries when True
    future=True               # SQLAlchemy 2.0 style
)