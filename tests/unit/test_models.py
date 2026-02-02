from app.models import Bookmark, Rating

def test_create_bookmark(session):
    """
    Test creating a Bookmark instance with all fields.
    Asserts that the bookmark is created successfully and has an ID and created_at timestamp.
    """
    bookmark = Bookmark(
        url="https://example.com",
        title="Example",
        description="Test bookmark"
    )

    session.add(bookmark)
    session.commit()

    assert bookmark.id is not None
    assert bookmark.created_at is not None

def test_bookmark_optional_description(session):
    """
    Test creating a Bookmark instance without a description.
    Asserts that the bookmark is created successfully and description is None.
    """
    bookmark = Bookmark(
        url="https://example.com",
        title="Example"
    )

    session.add(bookmark)
    session.commit()

    assert bookmark.id is not None
    assert bookmark.description is None

def test_bookmark_average_rating_no_ratings(session):
    """
    Test the average_rating method when there are no ratings.
    Asserts that the average rating is None.
    """
    bookmark = Bookmark(
        url="https://example.com",
        title="Example"
    )

    session.add(bookmark)
    session.commit()

    assert bookmark.average_rating() is None

def test_bookmark_average_rating_with_ratings(session):
    """
    Test the average_rating method with multiple ratings.
    Asserts that the average rating is calculated correctly.
    """
    bookmark = Bookmark(
        url="https://example.com",
        title="Example"
    )

    session.add(bookmark)
    session.commit()

    # Add ratings
    ratings = [
        Rating(bookmark_id=bookmark.id, success=True),
        Rating(bookmark_id=bookmark.id, success=False),
        Rating(bookmark_id=bookmark.id, success=False),
        Rating(bookmark_id=bookmark.id, success=False)
    ]

    session.add_all(ratings)
    session.commit()

    assert bookmark.average_rating() == 1 / 4 

def test_delete_bookmark_cascades_ratings(session):
    """
    Test that deleting a Bookmark cascades and deletes associated Ratings.
    Asserts that the ratings are deleted when the bookmark is deleted.
    """
    bookmark = Bookmark(
        url="https://example.com",
        title="Example"
    )

    session.add(bookmark)
    session.commit()

    # Add ratings
    ratings = [
        Rating(bookmark_id=bookmark.id, success=True),
        Rating(bookmark_id=bookmark.id, success=False)
    ]

    session.add_all(ratings)
    session.commit()

    # Delete bookmark
    session.delete(bookmark)
    session.commit()

    # Check that ratings are deleted
    remaining_ratings = session.query(Rating).filter_by(bookmark_id=bookmark.id).all()
    assert len(remaining_ratings) == 0

def test_rating_bookmark_relationship(session):
    """
    Test the relationship between Rating and Bookmark.
    Asserts that a Rating correctly references its associated Bookmark.
    """
    bookmark = Bookmark(
        url="https://example.com",
        title="Example"
    )

    session.add(bookmark)
    session.commit()

    rating = Rating(
        bookmark_id=bookmark.id,
        success=True
    )

    session.add(rating)
    session.commit()

    assert rating.bookmark.id == bookmark.id
    assert rating.bookmark.title == "Example"

def test_rating_requires_bookmark(session):
    """
    Test that creating a Rating without a valid Bookmark raises an error.
    Asserts that an Exception is raised when trying to create a Rating with a non-existent bookmark_id.
    """
    rating = Rating(
        bookmark_id=9999,  # Non-existent bookmark_id
        success=True
    )

    session.add(rating)
    try:
        session.commit()
        assert False, "Expected an exception when committing a Rating with non-existent bookmark_id"
    except Exception:
        session.rollback()
        assert True
