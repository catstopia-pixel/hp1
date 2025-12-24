from typing import List, Optional, Tuple
from sqlalchemy import func
from ..models import db, Review


def _clean(text: str) -> str:
    return (text or "").strip()


def _parse_rating(raw: str) -> int:
    try:
        rating = int(raw)
    except (TypeError, ValueError):
        raise ValueError("별점은 1~5의 정수여야 합니다.")
    if rating < 1 or rating > 5:
        raise ValueError("별점은 1~5 사이여야 합니다.")
    return rating


def create_review(title: str, content: str, rating_raw: str) -> Review:
    title = _clean(title)
    content = _clean(content)

    if not title:
        raise ValueError("제목(책/영화 이름)을 입력해 주세요.")
    if not content:
        raise ValueError("리뷰 내용을 입력해 주세요.")

    rating = _parse_rating(rating_raw)

    review = Review(title=title, content=content, rating=rating)
    db.session.add(review)
    db.session.commit()
    return review


def get_all_reviews() -> List[Review]:
    return Review.query.order_by(Review.created_at.desc(), Review.id.desc()).all()


def get_review(review_id: int) -> Optional[Review]:
    return Review.query.get(review_id)


def update_review(review_id: int, content: str, rating_raw: str) -> Review:
    review = get_review(review_id)
    if not review:
        raise ValueError("수정할 리뷰를 찾을 수 없습니다.")

    content = _clean(content)
    if not content:
        raise ValueError("리뷰 내용을 입력해 주세요.")

    rating = _parse_rating(rating_raw)

    review.content = content
    review.rating = rating
    db.session.commit()
    return review


def delete_review(review_id: int) -> None:
    review = get_review(review_id)
    if not review:
        raise ValueError("삭제할 리뷰를 찾을 수 없습니다.")

    db.session.delete(review)
    db.session.commit()


def get_average_rating() -> Tuple[float, int]:
    avg_value = db.session.query(func.avg(Review.rating)).scalar()
    count = db.session.query(func.count(Review.id)).scalar() or 0
    avg = float(avg_value) if avg_value is not None else 0.0
    return avg, int(count)
