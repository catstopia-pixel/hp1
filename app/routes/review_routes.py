from flask import Blueprint, render_template, request, redirect, url_for, flash
from ..services.review_service import (
    create_review,
    get_all_reviews,
    get_review,
    update_review,
    delete_review,
    get_average_rating,
)

review_bp = Blueprint("reviews", __name__)


@review_bp.get("/")
def index():
    reviews = get_all_reviews()
    avg, count = get_average_rating()
    avg_display = f"{avg:.1f}"
    return render_template("index.html", reviews=reviews, avg_display=avg_display, count=count)


@review_bp.get("/reviews/new")
def new_review():
    return render_template("new.html")


@review_bp.post("/reviews/new")
def create_review_post():
    try:
        create_review(
            title=request.form.get("title", ""),
            content=request.form.get("content", ""),
            rating_raw=request.form.get("rating", ""),
        )
        flash("리뷰가 저장되었습니다.", "success")
        return redirect(url_for("reviews.index"))
    except ValueError as e:
        flash(str(e), "error")
        return render_template(
            "new.html",
            form_title=request.form.get("title", ""),
            form_content=request.form.get("content", ""),
            form_rating=request.form.get("rating", ""),
        )


@review_bp.get("/reviews/<int:review_id>/edit")
def edit_review(review_id: int):
    review = get_review(review_id)
    if not review:
        flash("수정할 리뷰를 찾을 수 없습니다.", "error")
        return redirect(url_for("reviews.index"))
    return render_template("edit.html", review=review)


@review_bp.post("/reviews/<int:review_id>/edit")
def update_review_post(review_id: int):
    try:
        update_review(
            review_id=review_id,
            content=request.form.get("content", ""),
            rating_raw=request.form.get("rating", ""),
        )
        flash("리뷰가 수정되었습니다.", "success")
        return redirect(url_for("reviews.index"))
    except ValueError as e:
        flash(str(e), "error")
        review = get_review(review_id)
        if not review:
            return redirect(url_for("reviews.index"))
        # 입력 유지(실패 시)
        review.content = request.form.get("content", review.content)
        return render_template("edit.html", review=review)


@review_bp.post("/reviews/<int:review_id>/delete")
def delete_review_post(review_id: int):
    try:
        delete_review(review_id)
        flash("리뷰가 삭제되었습니다.", "success")
    except ValueError as e:
        flash(str(e), "error")
    return redirect(url_for("reviews.index"))
