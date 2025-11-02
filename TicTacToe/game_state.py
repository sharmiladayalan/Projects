from game_context import GameContext
from game_state_interface import GameState
from player import Player

class XTurnState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return False

class OTurnState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return False

class XWinState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return True

class OWinState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return True
