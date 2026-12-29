"""Mood model: one mood check-in per row.

Stores a score on a 1-10 scale with an optional note and a timestamp,
linked to the user who logged it.
The note is optional and defaults to None.
The timestamp defaults to the time the entry is created.
"""
from db import db
from datetime import datetime

class Mood(db.Model):
    __tablename__ = 'moods'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    score = db.Column(db.Integer, nullable=False)  # 1-10 scale
    note = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.now)

    def __init__(self, user_id, score, note=None):
        self.user_id = user_id
        self.score = score
        self.note = note