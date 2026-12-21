#!/usr/bin/python3
"""Defines the City class of the cities table, linked to the states."""
from sqlalchemy import Column, ForeignKey, Integer, String

from model_state import Base


class City(Base):
    """A city of the cities table, with an id, a name and a state id."""

    __tablename__ = "cities"
    id = Column(Integer, primary_key=True, autoincrement=True,
                nullable=False)
    name = Column(String(128), nullable=False)
    state_id = Column(Integer, ForeignKey("states.id"), nullable=False)
