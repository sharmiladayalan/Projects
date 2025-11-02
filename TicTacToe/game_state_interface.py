from abc import ABC, abstractmethod
from player import Player
from game_context import GameContext

class GameState(ABC):
    @abstractmethod
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

        @abstractmethod
        def is_game_over(self) -> bool:
            pass
