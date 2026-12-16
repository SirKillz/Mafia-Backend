import logging

from fastapi import APIRouter, Depends

from sqlalchemy import select, desc
from sqlalchemy.orm import Session, joinedload

from app.Auth.api_key import get_api_key
from app.Database.session_factory import get_db

from app.schema import ReadPlayer

from app.Database.models import Player, Player, GameParticipant, Game

players_router = APIRouter(prefix="/api/v1/players", tags=["Players"])
logger = logging.getLogger("app_logger") # Configure inside src/app/__main__.py

@players_router.get("", response_model=list[ReadPlayer])
async def get_players(
    api_key: dict = Depends(get_api_key),
    db: Session = Depends(get_db)
):
    
    logger.info(f"[{api_key['api_key']}] -  Received Request at GET: /api/v1/players")

    # Return the players
    stmt = select(Player)
    players = db.execute(stmt).scalars().all()

    return players

@players_router.get("/most-recent-game", response_model=list[ReadPlayer])
async def get_most_recent_game_players(
    api_key: dict = Depends(get_api_key),
    db: Session = Depends(get_db)
):
    logger.info(f"[{api_key['api_key']}] -  Received Request at GET: /api/v1/players/most-recent-game")

    stmt = (
        select(Game)
        .options(
            joinedload(Game.game_participants)
            .joinedload(GameParticipant.player)
        )
        .order_by(Game.played_at.desc())
        .limit(1)
        
    )
    most_recent_game: Game = db.execute(stmt).unique().scalars().first()

    if most_recent_game is None:
        return []

    return [game_participant.player for game_participant in most_recent_game.game_participants]