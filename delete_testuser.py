from sqlmodel import Session, select
from app.database import engine
from app.models import User

with Session(engine) as session:
    user = session.exec(select(User).where(User.username == "wonder")).first()
    if user:
        session.delete(user)
        session.commit()
        print("✅ Deleted wonder")
    else:
        print("ℹ️ No Alice wonder")


# from sqlmodel import Session, select
# from app.database import engine
# from app.models import Post

# with Session(engine) as session:
#     post = session.exec(select(Post).where(Post.id == 1)).first()
#     if post:
#         session.delete(post)
#         session.commit()
#         print("✅ Post deleted")
#     else:
#         print("ℹ️ No post found with id 1")

