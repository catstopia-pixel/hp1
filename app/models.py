from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

db = SQLAlchemy()


class Review(db.Model):
    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)   # 책/영화 이름
    content = db.Column(db.Text, nullable=False)        # 리뷰 내용
    rating = db.Column(db.Integer, nullable=False)      # 별점(1~5)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        CheckConstraint("rating >= 1 AND rating <= 5", name="ck_rating_1_5"),
    )

    def __repr__(self):
        return f"<Review id={self.id} title={self.title!r} rating={self.rating}>"
