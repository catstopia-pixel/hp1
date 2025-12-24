import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask instance 폴더에 DB를 고정 생성: instance/reviews.db
    # 절대경로로 만들어서 "실행 위치"에 영향 받지 않게 함
    INSTANCE_DIR = os.path.join(os.getcwd(), "instance")
    os.makedirs(INSTANCE_DIR, exist_ok=True)
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(INSTANCE_DIR, "reviews.db")
