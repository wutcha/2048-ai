import pytest
from engine.game import slide_row_left, move, legal_moves, free_spaces, spawn_tile, add_tile
from engine.game import Game

def test_slide_row_left():
    assert slide_row_left([1,2,1,2]) == ([1,2,1,2], 0)
    assert slide_row_left([1,2,2,1]) == ([1,3,1,0], 8)
    assert slide_row_left([1,1,2,2]) == ([2,3,0,0], 12)
    assert slide_row_left([1,1,2,0]) == ([2,2,0,0], 4)

def test_move():
    assert move([[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]], "DOWN")[0] == [[0,0,0,0],[0,0,0,0],[2,0,0,0],[2,0,0,0]]
    assert move([[2,0,0,0],[1,0,0,0],[1,0,0,0],[2,0,2,0]], "UP") == ([[2,0,2,0],[2,0,0,0],[2,0,0,0],[0,0,0,0]],4)
    assert move(move([[2,0,0,0],[1,0,0,0],[1,0,0,0],[2,0,2,0]], "UP")[0], "LEFT") == ([[3,0,0,0],[2,0,0,0],[2,0,0,0],[0,0,0,0]],8)

def test_legal_moves():
    assert not legal_moves([[1,2,1,2],[2,1,2,1],[1,2,1,2],[2,1,2,1]])
    assert len(legal_moves([[0,2,1,2],[2,1,2,1],[1,2,1,2],[2,1,2,1]]))==2
    assert len(legal_moves([[2,2,1,2],[2,1,2,1],[1,2,1,2],[2,1,2,1]]))==4
    assert len(legal_moves([[0,2,1,2],[0,1,2,1],[0,2,1,2],[0,1,2,1]]))==1

def test_free_spaces():
    assert free_spaces([[0,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]]) == [(0,0)]
    assert not free_spaces([[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]])
    assert len(free_spaces([[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]])) == 16

def test_add_tile():
    first_board = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
    second_board = [list(r) for r in first_board]
    add_tile(second_board,(0,0),2)
    assert second_board!=first_board
    assert second_board==[[2,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
        
        
            
        
            