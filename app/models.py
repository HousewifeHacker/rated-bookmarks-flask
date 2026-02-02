from .extensions import db


class Bookmark(db.Model):
    __tablename__ = "bookmark"

    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(2083), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    # delete the ratings when a bookmark is deleted
    # use 'back_populates' for explicit bidirectional relationship
    # one to many relationship
    ratings = db.relationship(
        'Rating',
        back_populates="bookmark",
        cascade='all, delete-orphan',
        lazy=True
    )

    def average_rating(self):
        if not self.ratings:
            return None
        total = sum(1 if rating.success else 0 for rating in self.ratings)
        return total / len(self.ratings)

    def __repr__(self):
        return f"<Bookmark {self.title} ({self.url})>"
    
class Rating(db.Model):
    __tablename__ = "rating"

    id = db.Column(db.Integer, primary_key=True)
    bookmark_id = db.Column(db.Integer, db.ForeignKey('bookmark.id'), nullable=False)
    success = db.Column(db.Boolean, nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    bookmark = db.relationship(
        "Bookmark",
        back_populates="ratings",
        lazy="select"
    )

    def __repr__(self):
        return f"<Rating {'up' if self.success else 'down'} for Bookmark ID {self.bookmark_id}>"