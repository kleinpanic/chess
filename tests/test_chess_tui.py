"""Headless smoke tests for the `chess` script (no curses screen, no Stockfish)."""

import importlib.machinery
import importlib.util
from pathlib import Path

import chess
import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "chess"


@pytest.fixture(scope="module")
def tui():
    loader = importlib.machinery.SourceFileLoader("chess_tui", str(SCRIPT))
    spec = importlib.util.spec_from_loader("chess_tui", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


CELL_W, CELL_H, START_X, START_Y = 6, 3, 20, 2


def click(tui, file, rank_row_from_top, color):
    """Square under a click in the middle of the cell at (column, row), counted from the top-left."""
    x = START_X + file * CELL_W + CELL_W // 2
    y = START_Y + rank_row_from_top * CELL_H + CELL_H // 2
    return tui.get_square_from_position(x, y, CELL_W, CELL_H, START_X, START_Y, color)


def test_import_does_not_start_engine(tui):
    assert callable(tui.main)
    assert set(tui.PIECE_SYMBOLS) == set("PNBRQKpnbrqk")


def test_click_mapping_white(tui):
    assert click(tui, 0, 0, chess.WHITE) == chess.A8
    assert click(tui, 7, 7, chess.WHITE) == chess.H1
    assert click(tui, 4, 6, chess.WHITE) == chess.E2


def test_click_mapping_black(tui):
    assert click(tui, 0, 0, chess.BLACK) == chess.H1
    assert click(tui, 7, 7, chess.BLACK) == chess.A8
    assert click(tui, 3, 6, chess.BLACK) == chess.E7


def test_click_outside_board(tui):
    assert tui.get_square_from_position(0, 0, CELL_W, CELL_H, START_X, START_Y, chess.WHITE) is None
    right_of_board = START_X + 8 * CELL_W
    assert tui.get_square_from_position(right_of_board, START_Y, CELL_W, CELL_H, START_X, START_Y, chess.WHITE) is None


def test_build_player_move(tui):
    board = chess.Board()
    assert tui.build_player_move(board, chess.E2, chess.E4) == chess.Move(chess.E2, chess.E4)
    assert tui.build_player_move(board, chess.E2, chess.E5) is None


def test_build_player_move_promotes_to_queen(tui):
    board = chess.Board("8/P7/8/8/8/8/8/k6K w - - 0 1")
    move = tui.build_player_move(board, chess.A7, chess.A8)
    assert move == chess.Move(chess.A7, chess.A8, promotion=chess.QUEEN)


def test_find_stockfish_returns_path_or_none(tui):
    path = tui.find_stockfish()
    assert path is None or Path(path).exists()
