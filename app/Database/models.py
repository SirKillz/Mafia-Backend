from datetime import datetime

# SQL Alchemy Columns:
from sqlalchemy import (
    Integer,
    BigInteger,
    String,
    DateTime,
    ForeignKey,
    Boolean
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base()

class Team(Base):
    __tablename__ = "teams"
    team_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)

class Role(Base):
    __tablename__ = "roles"
    role_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    role_name: Mapped[str] = mapped_column(String(50), nullable=False)

class Player(Base):
    __tablename__ = "players"
    player_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[int] = mapped_column(String(256))

class Game(Base):
    __tablename__ = "games"
    game_id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    played_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    approved: Mapped[bool] = mapped_column(Boolean, nullable=False)
    winning_team: Mapped[int] = mapped_column(Integer, ForeignKey("teams.team_id"), nullable=False)
    player_count: Mapped[int] = mapped_column(Integer)
    mafia_count: Mapped[int] = mapped_column(Integer)
    mafia_kill_power: Mapped[int] = mapped_column(Integer)
    day_count: Mapped[int] = mapped_column(Integer)
    night_count: Mapped[int] = mapped_column(Integer)

    # Game Participant Relationship bi-directional
    game_participants: Mapped[list["GameParticipant"]] = relationship("GameParticipant", back_populates="game")

class GameParticipant(Base):
    __tablename__ = "game_participants"
    game_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("games.game_id"), primary_key=True)
    player_id: Mapped[int] = mapped_column(Integer, ForeignKey("players.player_id"), primary_key=True)
    role_id: Mapped[int] = mapped_column(Integer, ForeignKey("roles.role_id"), nullable=False)
    team_id: Mapped[int] = mapped_column(Integer, ForeignKey("teams.team_id"), nullable=False)
    days_survived: Mapped[int] = mapped_column(Integer)
    nights_survived: Mapped[int] = mapped_column(Integer)
    successful_spy_checks: Mapped[int] = mapped_column(Integer)
    spy_check_opportunities: Mapped[int] = mapped_column(Integer)
    medic_self_saves: Mapped[int] = mapped_column(Integer)
    successful_medic_saves: Mapped[int] = mapped_column(Integer)
    medic_save_opportunities: Mapped[int] = mapped_column(Integer)
    successful_assassin_shots: Mapped[int] = mapped_column(Integer)
    assassin_shot_attempts: Mapped[int] = mapped_column(Integer)

    # Game Relationship bi-directional
    game: Mapped["Game"] = relationship("Game", back_populates="game_participants")

    # Player Relationship
    player: Mapped["Player"] = relationship()