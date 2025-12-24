import os
from flask import Flask
from app.config import Config
from app.models import db
from app.routes.review_routes import review_bp


def create_app():
    # instance 폴더 사용(로컬 SQLite 파일 생성 위치)
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # instance 폴더가 없으면 생성
    os.makedirs(app.instance_path, exist_ok=True)

    # DB 연결 초기화
    db.init_app(app)

    # Blueprint 등록
    app.register_blueprint(review_bp)

    # 테이블 없으면 생성(과제용 단순 방식)
    with app.app_context():
        db.create_all()

    return app
