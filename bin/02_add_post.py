from datetime import datetime as dt
from api import app, db
from api.models import Post

current_date = dt.today().date()
new_post = Post(
    title="A new morning",
    description="A new morning details",
    created_at=current_date
)
newer_post = Post(
    title="A new afternoon",
    description="A new afternoon details",
    created_at=current_date
)

with app.app_context():
    db.session.add(new_post)
    db.session.commit()
    db.session.add(newer_post)
    db.session.commit()
