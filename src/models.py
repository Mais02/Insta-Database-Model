import enum
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, DateTime, ForeignKey, Integer, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(20), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(60), nullable=False)
    email: Mapped[str] = mapped_column(
        String(120), unique=True, nullable=False)

    posts: Mapped["Post"] = relationship( back_populates="user")

    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            "first_name": self.firstname,
            "last_name": self.lastname,
            "email": self.email
            # do not serialize the password, its a security breach
        }


class Post(db.Model):
    __tablename__ = "post"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)

    user: Mapped["User"] = relationship(back_populates="post")

    def serialize(self):
        return {
            "id": self.id,
        }
    

class TypeMedia(enum.Enum):
        IMAGE = "image"
        VIDEO = "video"
        AUDIO = "audio"


class Media(db.Model):
    __tablename__ = "media"
    id: Mapped[int] = mapped_column(primary_key=True)
    type_media: Mapped[TypeMedia] = mapped_column(Enum(TypeMedia), nullable=False)
    url: Mapped[str] = mapped_column(String(120), nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"), nullable=False)

    post: Mapped["Post"] = relationship(back_populates="media")

    def serialize(self):
        return {
            "id": self.id,
            "type_media": self.type_media.value,
            "url": self.url
        }
    

class Comment(db.Model):
    __tablename__ = "comment"
    id: Mapped[int] = mapped_column(primary_key=True)
    comment_text: Mapped[str] = mapped_column(String(250), nullable=True)
    author_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"), nullable=False)

    author: Mapped["User"] = relationship(back_populates="comment")
    post: Mapped["Post"] = relationship(back_populates="comment")

    def serialize(self):
        return {
            "id": self.id,
            "comment_text": self.comment_text
        }
    

